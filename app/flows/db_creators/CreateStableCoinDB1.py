from app.configuration.settings import settings
from app.constants.ERC20StableCoinsConstants import ERC20_FROM_NODE, ERC20_TO_NODE
from app.db_connectors.ArangoDBConnector import ArangoDBConnector
from app.loader.AppBaseLoader import AppBaseLoader
from app.pipelines.BasePIpeLine import BasePipeline
from app.readers.BigCsvReader import BigCsvBaseReader
from app.transformers.AppBaseTransformer import AppBaseTransformer
from app.transformers.DataFrameToEdgeTransformer import DataFrameToEdgeTransformer
from app.transformers.NormalizeERC20Data import NormalizeERC20Data
from app.writers.EdgeDtoToArangoDB import AppBigCsvEdgeDtoMapper


def get_arango_db_connector() -> ArangoDBConnector:
    return ArangoDBConnector(settings.ARANGO_1_URI, settings.ARANGO_1_DBASE_1, settings.ARANGO_1_USER, settings.ARANGO_1_PASS)

def build_data_pipelines(arango_connector : ArangoDBConnector, edge_collection_name : str,  node_collection_name : str) -> list[BasePipeline]:
    parent_directory : str = settings.ARANGO_1_DBASE_1_CSV_FOLDER
    csv_files : list[str] = settings.ARANGO_1_DBASE_1_CSV_INPUTS.split(",")
    data : list[BasePipeline] = []
    for element in csv_files:
        path : str = parent_directory + element
        reader : BigCsvBaseReader = BigCsvBaseReader(path,chunk_size = settings.ARANGO_1_DBASE_1_CSV_CHUNK_SIZE)
        writer : AppBigCsvEdgeDtoMapper = AppBigCsvEdgeDtoMapper(arango_connector, edge_collection_name, node_collection_name)
        transformers : list[AppBaseTransformer] = [
            NormalizeERC20Data(),
            DataFrameToEdgeTransformer(ERC20_FROM_NODE, ERC20_TO_NODE)
        ]
        data.append(BasePipeline(reader, transformers, writer))
    return data


class CreateStableCoinDB1:
    arango_db : ArangoDBConnector  = get_arango_db_connector()
    loader : AppBaseLoader = AppBaseLoader(build_data_pipelines(arango_db, settings.ARANGO_1_DBASE_1_COLLECTION_EDGES, settings.ARANGO_1_DBASE_1_COLLECTION_NODES))

    def construct(self) -> None:
        self.arango_db.drop_database()
        self.arango_db.create_database()
        self.arango_db.drop_collection(settings.ARANGO_1_DBASE_1_COLLECTION_NODES)
        self.arango_db.create_collection(settings.ARANGO_1_DBASE_1_COLLECTION_NODES)
        self.arango_db.drop_collection(settings.ARANGO_1_DBASE_1_COLLECTION_EDGES)
        self.arango_db.create_collection(settings.ARANGO_1_DBASE_1_COLLECTION_EDGES, True)
        self.loader.run()
        return
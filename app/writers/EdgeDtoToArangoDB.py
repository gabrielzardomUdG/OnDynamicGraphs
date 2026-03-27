from abc import ABC
from typing import Any

from app.db_connectors.ArangoDBConnector import ArangoDBConnector
from app.dtos.SimpleEdgeDto import SimpleEdgeDTO
from app.errors.AppControlledError import AppControlledError
from app.writers.AppBaseWriter import AppBaseWriter


class AppBigCsvEdgeDtoMapper(AppBaseWriter):

    def __init__(self, arangodb : ArangoDBConnector, edge_collection_name : str, node_collection_name : str):
        self.arangodb : ArangoDBConnector = arangodb
        self.edge_collection_name : str = edge_collection_name
        self.node_collection_name : str = node_collection_name

    def write(self, edge_list : list[SimpleEdgeDTO]) -> Any:
        node_keys = {edge.from_node for edge in edge_list} | {edge.to_node for edge in edge_list}
        node_documents = [{"_key": key} for key in node_keys]
        self.arangodb.insert_document(self.node_collection_name, node_documents, overwrite=True)

        edge_documents = [self._to_edge_document(edge) for edge in edge_list]
        return self.arangodb.insert_document(self.edge_collection_name, edge_documents, overwrite=True)

    def _to_edge_document(self, edge: SimpleEdgeDTO) -> dict:
        block_number = edge.data["block_number"]
        transaction_index = edge.data["transaction_index"]

        return {
            "_key": f"{block_number}_{transaction_index}",
            "_from": f"{self.node_collection_name}/{edge.from_node}",
            "_to": f"{self.node_collection_name}/{edge.to_node}",
            **edge.data
        }
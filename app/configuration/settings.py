import logging
from pathlib import Path

from pydantic import ConfigDict
from pydantic_settings import BaseSettings

class AppSettings(BaseSettings):
    model_config = ConfigDict(env_file=Path(__file__).parent.parent / ".env", env_file_encoding="utf-8") # app/.env
    PROJECT_NAME : str = "OnDynamicGraphs"
    ARANGO_1_URI : str
    ARANGO_1_USER : str
    ARANGO_1_PASS : str
    ARANGO_1_DBASE_1 : str
    ARANGO_1_DBASE_1_COLLECTION_NODES : str
    ARANGO_1_DBASE_1_COLLECTION_EDGES : str
    ARANGO_1_DBASE_1_CSV_FOLDER : str
    ARANGO_1_DBASE_1_CSV_INPUTS : str
    ARANGO_1_DBASE_1_CSV_CHUNK_SIZE : int

settings = AppSettings()
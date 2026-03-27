from app.configuration.settings import settings
from app.flows.db_creators.CreateStableCoinDB1 import CreateStableCoinDB1
from app.readers.BigCsvReader import BigCsvBaseReader

"""
test : BigCsvBaseReader = BigCsvBaseReader("../datasets/raw/snap_standford/ERC20-stablecoins/token_transfers.csv", chunk_size=5)
print("--------------------")
print(test)
for i in range(0, 3):
    print(test.read_next_chunk())

print(settings.PROJECT_NAME)
print(settings.ARANGO_1_URI)
"""

flow : CreateStableCoinDB1 = CreateStableCoinDB1()
flow.construct()
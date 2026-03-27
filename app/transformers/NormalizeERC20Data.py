import pandas as pd

from app.transformers.AppBaseTransformer import AppBaseTransformer

DAI_CONTRACT  = "0x6b175474e89094c44da98b954eedeac495271d0f"
USDT_CONTRACT = "0xdac17f958d2ee523a2206206994597c13d831ec7"
USDC_CONTRACT = "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"

CONTRACT_MAP = {
    DAI_CONTRACT:  {"token": "DAI",  "decimals": 1e18},
    USDT_CONTRACT: {"token": "USDT", "decimals": 1e6},
    USDC_CONTRACT: {"token": "USDC", "decimals": 1e6},
}
class NormalizeERC20Data(AppBaseTransformer[pd.DataFrame, pd.DataFrame]):
    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()

        df["time_stamp"] = pd.to_datetime(df["time_stamp"], unit="s", utc=True) \
            .dt.strftime("%Y-%m-%dT%H:%M:%S.000Z")

        df["token"] = df["contract_address"].map(
            lambda x: CONTRACT_MAP.get(x, {}).get("token", "UNKNOWN")
        )

        cols = ["block_number", "transaction_index", "from_address", "to_address",
                "time_stamp", "contract_address", "token", "value"]
        df = df[cols]
        return df

import pandas as pd
from app.transformers.AppBaseTransformer import AppBaseTransformer, T, U


class InstanceFromNumberTransformer(AppBaseTransformer[pd.DataFrame, pd.DataFrame]):

    def __init__(self, start_number: int, reference_numeric_column : str):
        self.start_number = start_number
        self.reference_numeric_column = reference_numeric_column

    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        df = data.copy()
        df.insert(0, "instance", df[self.reference_numeric_column] - self.start_number)
        return df
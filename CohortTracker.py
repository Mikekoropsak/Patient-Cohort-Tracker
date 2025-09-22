class CohortTracker:
    def __init__(self):
        self.records = []

    def log(self, step_name, df, group_col=None):
        if group_col and group_col in df.columns:
            # Group counts by group_col
            counts = df[group_col].value_counts().to_dict()
            total = len(df)
            record = {"step": step_name, "total": total}
            for group, count in counts.items():
                record[f"{group}"] = count
            self.records.append(record)
        else:
            self.records.append({"step": step_name, "total": len(df)})

    def summary(self):
        return pd.DataFrame(self.records)
    
tracker = CohortTracker()

### Example usage ###
# tracker.log("Total initial patients", starting_dataframe)
# tracker.log("Patients receiving medications", dataframe, group_col='medication_column')

from load import load_data

def run_pipeline():
    print("Starting ETL pipeline..")
    load_data()

    print("ETL pipeline completed successfully.")


    if __name__ == "__main__":
     run_pipeline()
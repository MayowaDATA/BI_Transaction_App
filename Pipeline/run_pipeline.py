from ETL.data_transformation import transform_data
from Dashboard.test_app import test_run

if __name__== "__main__":

    transform_data()
    test_run()

    print("Pipeline completed successfully")

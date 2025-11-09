import sys
import os

# Add the 'src' directory to the Python path
# This allows us to import our custom modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from components.data_ingestion import DataIngestion
from components.data_transformation import DataTransformation
from components.model_trainer import ModelTrainer
from exception import CustomException
from logger import logging

class TrainPipeline:
    def __init__(self):
        self.data_ingestion = DataIngestion()
        self.data_transformation = DataTransformation()
        self.model_trainer = ModelTrainer()

    def run(self):
        logging.info("Training pipeline started.")
        try:
            # Step 1: Data Ingestion
            logging.info("Running Data Ingestion...")
            # This will read 'notebook/data/StudentsPerformance.csv'
            # and create train.csv and test.csv in the 'artifacts' folder
            raw_path, train_path, test_path = self.data_ingestion.initiate_data_ingestion()
            logging.info(f"Data ingested. Train data at: {train_path}, Test data at: {test_path}")

            # Step 2: Data Transformation
            logging.info("Running Data Transformation...")
            # This uses the new train.csv and test.csv
            train_arr, test_arr, preprocessor_path = self.data_transformation.initiate_data_transformation(
                train_path, test_path
            )
            logging.info(f"Data transformed. Preprocessor saved at: {preprocessor_path}")

            # Step 3: Model Training
            logging.info("Running Model Training...")
            # This finds the best model and saves it as 'model.pkl'
            report, model = self.model_trainer.initiate_model_training(train_arr, test_arr)
            
            print("--- Model Training Complete ---")
            print(f"Best Model Found: {model}")
            print("Model Evaluation Report:")
            print(report)
            logging.info("Training pipeline completed successfully.")

        except Exception as e:
            logging.error(f"Error in training pipeline: {e}")
            raise CustomException(e, sys)

# This makes the script runnable
if __name__ == "__main__":
    pipeline = TrainPipeline()
    pipeline.run()
from sklearn.ensemble import IsolationForest
import numpy as np
import logging

class RiskSentinel:
    def __init__(self, contamination=0.01):
        self.model = IsolationForest(contamination=contamination, random_state=42)
        self.is_trained = False

    def train(self, data):
        """
        Trains the Isolation Forest model on historical thermal data.
        'data' should be a 2D numpy array where each row is a sample of thermal features.
        """
        self.model.fit(data)
        self.is_trained = True
        logging.info("RiskSentinel model trained.")

    def detect_anomalies(self, current_data):
        """
        Predicts anomalies in the current data.
        Returns -1 for anomalies and 1 for normal data.
        """
        if not self.is_trained:
            # Fallback or initial training logic if no model exists
            logging.warning("Model not trained. Returning default 'normal'.")
            return np.ones(len(current_data))
        
        predictions = self.model.predict(current_data)
        return predictions

    def trigger_sos(self, anomaly_coords):
        """
        Simulates an SOS notification trigger.
        """
        for coord in anomaly_coords:
            logging.critical(f"SOS TRIGGERED: Potential fire or illegal activity detected at {coord}")
            # Here we would call an external API (Firebase, Twilio, etc.)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    rs = RiskSentinel()
    
    # Synthetic training data (normal temperatures)
    train_data = np.random.normal(30, 2, (1000, 1)) # Mean 30C, SD 2
    rs.train(train_data)
    
    # Synthetic test data with an anomaly (70C)
    test_data = np.array([[31], [29], [70], [32]])
    results = rs.detect_anomalies(test_data)
    
    anomalies = np.where(results == -1)[0]
    if len(anomalies) > 0:
        rs.trigger_sos([f"Coord_{i}" for i in anomalies])

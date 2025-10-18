import torch
import torch.nn as nn
import pandas as pd
import numpy as np

class PatientOutcomeModel:
    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = self._load_model()
        
    def _load_model(self):
        model = PatientOutcomeLSTM(
            input_size=20,  # Number of input features
            hidden_size=128,
            num_layers=2,
            output_size=3  # mortality, length_of_stay, readmission
        )
        model = model.to(self.device)
        # In production, load trained weights here
        model.eval()
        return model
    
    def predict(self, patient_data):
        try:
            # Preprocess data
            processed_data = self._preprocess_data(patient_data)
            data_tensor = torch.FloatTensor(processed_data).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                mortality_risk, los_pred, readmission_risk = self.model(data_tensor)
                
            prediction = {
                "mortality_risk": float(torch.sigmoid(mortality_risk)),
                "length_of_stay": float(los_pred),
                "readmission_risk": float(torch.sigmoid(readmission_risk)),
            }
            
            return prediction
        except Exception as e:
            raise Exception(f"Prediction failed: {str(e)}")
    
    def _preprocess_data(self, patient_data):
        # Convert raw patient data into model-ready format
        # In production, implement proper preprocessing pipeline
        return np.zeros(20)  # Placeholder

class PatientOutcomeLSTM(nn.Module):
    def __init__(self, input_size, hidden_size, num_layers, output_size):
        super(PatientOutcomeLSTM, self).__init__()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        
        self.lstm = nn.LSTM(
            input_size=input_size,
            hidden_size=hidden_size,
            num_layers=num_layers,
            batch_first=True,
            dropout=0.2
        )
        
        self.mortality_head = nn.Linear(hidden_size, 1)
        self.los_head = nn.Linear(hidden_size, 1)
        self.readmission_head = nn.Linear(hidden_size, 1)
        
    def forward(self, x):
        # LSTM forward pass
        lstm_out, _ = self.lstm(x)
        last_hidden = lstm_out[:, -1, :]
        
        # Multiple prediction heads
        mortality = self.mortality_head(last_hidden)
        los = self.los_head(last_hidden)
        readmission = self.readmission_head(last_hidden)
        
        return mortality.squeeze(), los.squeeze(), readmission.squeeze()
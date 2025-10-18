import torch
import torch.nn as nn
from torchvision import models, transforms
import torch.nn.functional as F

class PneumoniaModel:
    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = self._load_model()
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
        ])
    
    def _load_model(self):
        model = models.densenet121(pretrained=True)
        num_ftrs = model.classifier.in_features
        model.classifier = nn.Sequential(
            nn.Linear(num_ftrs, 512),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(512, 2)
        )
        model = model.to(self.device)
        # In production, load trained weights here
        model.eval()
        return model
    
    def predict(self, image):
        try:
            # Preprocess image
            image = self.transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                outputs = self.model(image)
                probabilities = F.softmax(outputs, dim=1)
                
            prediction = {
                "pneumonia_probability": float(probabilities[0][1]),
                "normal_probability": float(probabilities[0][0]),
                "prediction": "Pneumonia detected" if probabilities[0][1] > 0.5 else "Normal",
                "confidence": float(max(probabilities[0])),
            }
            
            return prediction
        except Exception as e:
            raise Exception(f"Prediction failed: {str(e)}")
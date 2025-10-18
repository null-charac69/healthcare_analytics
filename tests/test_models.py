import pytest
import torch
import numpy as np
from PIL import Image
from ml_models.brain_tumor import BrainTumorModel
from ml_models.pneumonia import PneumoniaModel
from ml_models.patient_outcomes import PatientOutcomeModel

@pytest.fixture
def brain_tumor_model():
    return BrainTumorModel()

@pytest.fixture
def pneumonia_model():
    return PneumoniaModel()

@pytest.fixture
def patient_outcome_model():
    return PatientOutcomeModel()

@pytest.fixture
def sample_image():
    # Create a sample 224x224 RGB image
    return Image.fromarray(np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8))

def test_brain_tumor_model_prediction(brain_tumor_model, sample_image):
    result = brain_tumor_model.predict(sample_image)
    
    assert isinstance(result, dict)
    assert 'tumor_probability' in result
    assert 'normal_probability' in result
    assert 'prediction' in result
    assert 'confidence' in result
    
    assert 0 <= result['tumor_probability'] <= 1
    assert 0 <= result['normal_probability'] <= 1
    assert isinstance(result['prediction'], str)
    assert 0 <= result['confidence'] <= 1

def test_pneumonia_model_prediction(pneumonia_model, sample_image):
    result = pneumonia_model.predict(sample_image)
    
    assert isinstance(result, dict)
    assert 'pneumonia_probability' in result
    assert 'normal_probability' in result
    assert 'prediction' in result
    assert 'confidence' in result
    
    assert 0 <= result['pneumonia_probability'] <= 1
    assert 0 <= result['normal_probability'] <= 1
    assert isinstance(result['prediction'], str)
    assert 0 <= result['confidence'] <= 1

def test_patient_outcome_model_prediction(patient_outcome_model):
    sample_data = {
        'age': 65,
        'gender': 'male',
        'temperature': 37.5,
        'heart_rate': 80,
        'respiratory_rate': 16,
        'systolic_bp': 120,
        'diastolic_bp': 80,
        'oxygen_saturation': 98,
        'consciousness': 'alert',
        'primary_diagnosis': 'pneumonia'
    }
    
    result = patient_outcome_model.predict(sample_data)
    
    assert isinstance(result, dict)
    assert 'mortality_risk' in result
    assert 'length_of_stay' in result
    assert 'readmission_risk' in result
    
    assert 0 <= result['mortality_risk'] <= 1
    assert result['length_of_stay'] > 0
    assert 0 <= result['readmission_risk'] <= 1

def test_brain_tumor_model_invalid_input(brain_tumor_model):
    with pytest.raises(Exception):
        brain_tumor_model.predict(None)

def test_pneumonia_model_invalid_input(pneumonia_model):
    with pytest.raises(Exception):
        pneumonia_model.predict(None)

def test_patient_outcome_model_invalid_input(patient_outcome_model):
    with pytest.raises(Exception):
        patient_outcome_model.predict(None)
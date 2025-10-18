import pytest
from fastapi.testclient import TestClient
from PIL import Image
import numpy as np
import io
from main import app

client = TestClient(app)

@pytest.fixture
def sample_image():
    # Create a sample 224x224 RGB image
    img = Image.fromarray(np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8))
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_byte_arr = img_byte_arr.getvalue()
    return img_byte_arr

def test_brain_mri_endpoint(sample_image):
    files = {'file': ('test.png', sample_image, 'image/png')}
    response = client.post('/api/analyze/brain-mri', files=files)
    
    assert response.status_code == 200
    result = response.json()
    
    assert 'tumor_probability' in result
    assert 'normal_probability' in result
    assert 'prediction' in result
    assert 'confidence' in result

def test_chest_xray_endpoint(sample_image):
    files = {'file': ('test.png', sample_image, 'image/png')}
    response = client.post('/api/analyze/chest-xray', files=files)
    
    assert response.status_code == 200
    result = response.json()
    
    assert 'pneumonia_probability' in result
    assert 'normal_probability' in result
    assert 'prediction' in result
    assert 'confidence' in result

def test_patient_outcome_endpoint():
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
    
    response = client.post('/api/predict/patient-outcome', json=sample_data)
    
    assert response.status_code == 200
    result = response.json()
    
    assert 'mortality_risk' in result
    assert 'length_of_stay' in result
    assert 'readmission_risk' in result

def test_brain_mri_invalid_file():
    response = client.post('/api/analyze/brain-mri', files={'file': ('test.txt', b'invalid data', 'text/plain')})
    assert response.status_code == 500

def test_chest_xray_invalid_file():
    response = client.post('/api/analyze/chest-xray', files={'file': ('test.txt', b'invalid data', 'text/plain')})
    assert response.status_code == 500

def test_patient_outcome_invalid_data():
    response = client.post('/api/predict/patient-outcome', json={})
    assert response.status_code == 500
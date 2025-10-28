import axios from 'axios';

const api = axios.create({
    baseURL: 'http://127.0.0.1:5000/api',
});

export const uploadFile = (file) => {
    const formData = new FormData();
    formData.append('file', file);
    return api.post('/upload', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
};

export const getDatasets = () => api.get('/datasets');

export const analyzeDataset = (datasetId, query) => {
    return api.post('/analyze', { dataset_id: datasetId, query });
};

export const getAnalyses = (datasetId) => api.get(`/analyses/${datasetId}`);

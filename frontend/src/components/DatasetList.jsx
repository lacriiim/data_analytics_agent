import React, { useState, useEffect } from 'react';
import { getDatasets } from '../services/api';

function DatasetList({ onDatasetSelect }) {
    const [datasets, setDatasets] = useState([]);

    useEffect(() => {
        const fetchDatasets = async () => {
            try {
                const response = await getDatasets();
                setDatasets(response.data);
            } catch (error) {
                console.error('Error fetching datasets', error);
            }
        };

        fetchDatasets();
    }, []);

    return (
        <div>
            <h2>Uploaded Datasets</h2>
            <ul>
                {datasets.map((dataset) => (
                    <li key={dataset.id} onClick={() => onDatasetSelect(dataset)}>
                        {dataset.filename}
                    </li>
                ))}
            </ul>
        </div>
    );
}

export default DatasetList;

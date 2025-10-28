import React, { useState } from 'react';
import FileUpload from './components/FileUpload';
import DatasetList from './components/DatasetList';
import ChatInterface from './components/ChatInterface';

function App() {
    const [selectedDataset, setSelectedDataset] = useState(null);

    return (
        <div className="App">
            <header className="App-header">
                <h1>Data Analytics Agent</h1>
            </header>
            <main>
                <FileUpload />
                <DatasetList onDatasetSelect={setSelectedDataset} />
                {selectedDataset && <ChatInterface dataset={selectedDataset} />}
            </main>
        </div>
    );
}

export default App;

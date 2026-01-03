import React from 'react';
import { MapContainer, TileLayer, Marker, Popup, Circle } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';

const MapView = () => {
    const position = [19.0760, 72.8777]; // Default to Mumbai/Maharashtra area

    return (
        <div className="h-full w-full relative">
            <MapContainer center={position} zoom={13} style={{ height: '100%', width: '100%' }}>
                <TileLayer
                    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                    attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                />
                <Circle center={position} radius={500} pathOptions={{ color: '#A67C5D', fillColor: '#A67C5D' }}>
                    <Popup>Monitoring Zone A</Popup>
                </Circle>
            </MapContainer>

            <div className="absolute top-4 right-4 z-[1000] glass-card p-4 w-64 text-forest-900">
                <h3 className="font-bold border-b border-forest-800/20 pb-2 mb-2">Map Legend</h3>
                <div className="flex items-center space-x-2 mb-1">
                    <div className="w-4 h-4 rounded-full bg-forest-accent"></div>
                    <span>Anomaly Detected</span>
                </div>
                <div className="flex items-center space-x-2">
                    <div className="w-4 h-4 rounded-full bg-green-500"></div>
                    <span>Healthy Tree Cluster</span>
                </div>
            </div>
        </div>
    );
};

export default MapView;

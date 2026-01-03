import React from 'react';
import { TreePine, AlertTriangle, Wallet, Users } from 'lucide-react';

const Dashboard = () => {
    const stats = [
        { title: 'Tree Crown Count', value: '12,450', icon: <TreePine />, color: 'text-green-600' },
        { title: 'Active Anomalies', value: '3', icon: <AlertTriangle />, color: 'text-red-500' },
        { title: 'Community Payouts', value: '$45,200', icon: <Wallet />, color: 'text-forest-accent' },
        { title: 'Active Watchers', value: '124', icon: <Users />, color: 'text-forest-800' }
    ];

    return (
        <div className="p-6 space-y-6 bg-forest-cream min-h-full">
            <header className="flex justify-between items-center">
                <h1 className="text-3xl font-bold text-forest-900">Forest Dashboard</h1>
                <button className="btn-accent">Export Audit Log</button>
            </header>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                {stats.map((stat, idx) => (
                    <div key={idx} className="bg-white p-6 rounded-2xl shadow-sm border border-forest-800/10 hover:shadow-md transition-shadow">
                        <div className={`p-2 rounded-lg inline-block mb-4 bg-opacity-10 ${stat.color.replace('text', 'bg')}`}>
                            {React.cloneElement(stat.icon, { className: `w-6 h-6 ${stat.color}` })}
                        </div>
                        <p className="text-forest-800/60 text-sm font-medium">{stat.title}</p>
                        <p className="text-2xl font-bold text-forest-900">{stat.value}</p>
                    </div>
                ))}
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                <div className="lg:col-span-2 bg-white rounded-2xl shadow-sm p-6 border border-forest-800/10">
                    <h2 className="text-xl font-bold text-forest-900 mb-4">Conservation Performance</h2>
                    <div className="h-64 bg-forest-cream/30 rounded-xl flex items-center justify-center border-2 border-dashed border-forest-800/20">
                        Chart Placeholder (Conservation over time)
                    </div>
                </div>
                <div className="bg-white rounded-2xl shadow-sm p-6 border border-forest-800/10">
                    <h2 className="text-xl font-bold text-forest-900 mb-4">Recent Alerts</h2>
                    <div className="space-y-4">
                        {[1, 2, 3].map(i => (
                            <div key={i} className="flex items-start space-x-3 p-3 rounded-lg bg-red-50 border border-red-100">
                                <AlertTriangle className="w-5 h-5 text-red-500 shrink-0" />
                                <div>
                                    <p className="text-sm font-bold text-red-900">Thermal Anomaly Detected</p>
                                    <p className="text-xs text-red-700">Sector 4-B • 2 mins ago</p>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;

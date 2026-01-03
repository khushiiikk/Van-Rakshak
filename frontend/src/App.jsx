import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import { LayoutDashboard, Map as MapIcon, Wallet, Settings, Menu, X } from 'lucide-react';
import Dashboard from './components/Dashboard';
import MapView from './components/MapView';

const SidebarLink = ({ to, icon, label, active }) => (
    <Link
        to={to}
        className={`flex items-center space-x-3 p-3 rounded-xl transition-all duration-200 ${active
                ? 'bg-forest-accent text-white shadow-lg shadow-forest-accent/20'
                : 'text-forest-cream/60 hover:bg-white/10 hover:text-white'
            }`}
    >
        {icon}
        <span className="font-medium">{label}</span>
    </Link>
);

const AppContent = () => {
    const [isSidebarOpen, setSidebarOpen] = useState(true);
    const location = useLocation();

    return (
        <div className="flex h-screen bg-forest-cream overflow-hidden">
            {/* Sidebar */}
            <aside
                className={`${isSidebarOpen ? 'w-64' : 'w-20'
                    } bg-forest-900 transition-all duration-300 flex flex-col p-4 z-50`}
            >
                <div className="flex items-center space-x-3 mb-10 px-2">
                    <div className="w-10 h-10 bg-forest-accent rounded-lg flex items-center justify-center">
                        <span className="text-white font-bold text-xl">V</span>
                    </div>
                    {isSidebarOpen && <span className="text-white font-bold text-xl">Van-Rakshak</span>}
                </div>

                <nav className="flex-1 space-y-2">
                    <SidebarLink
                        to="/"
                        icon={<LayoutDashboard className="w-5 h-5" />}
                        label={isSidebarOpen ? "Dashboard" : ""}
                        active={location.pathname === '/'}
                    />
                    <SidebarLink
                        to="/map"
                        icon={<MapIcon className="w-5 h-5" />}
                        label={isSidebarOpen ? "Live Map" : ""}
                        active={location.pathname === '/map'}
                    />
                    <SidebarLink
                        to="/payouts"
                        icon={<Wallet className="w-5 h-5" />}
                        label={isSidebarOpen ? "Payouts" : ""}
                        active={location.pathname === '/payouts'}
                    />
                </nav>

                <div className="mt-auto pt-10 border-t border-white/10">
                    <SidebarLink
                        to="/settings"
                        icon={<Settings className="w-5 h-5" />}
                        label={isSidebarOpen ? "Settings" : ""}
                        active={location.pathname === '/settings'}
                    />
                    <button
                        onClick={() => setSidebarOpen(!isSidebarOpen)}
                        className="mt-4 w-full flex items-center justify-center p-2 text-white/40 hover:text-white"
                    >
                        {isSidebarOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
                    </button>
                </div>
            </aside>

            {/* Main Content */}
            <main className="flex-1 relative overflow-auto">
                <Routes>
                    <Route path="/" element={<Dashboard />} />
                    <Route path="/map" element={<MapView />} />
                    <Route path="/payouts" element={<div className="p-10 font-bold text-2xl">Payout Engine Monitoring UI</div>} />
                </Routes>
            </main>
        </div>
    );
};

const App = () => (
    <Router>
        <AppContent />
    </Router>
);

export default App;

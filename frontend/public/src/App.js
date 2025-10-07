import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ConfigProvider } from 'antd';
import ruRU from 'antd/locale/ru_RU';
import AppLayout from './components/Layout/AppLayout';
import OrdersPage from './pages/OrdersPage';
import CatalogPage from './pages/CatalogPage';
import WarehousePage from './pages/WarehousePage';
import AnalyticsPage from './pages/AnalyticsPage';
import DeliveryPage from './pages/DeliveryPage';
import './App.css';

function App() {
  return (
    <ConfigProvider locale={ruRU}>
      <Router>
        <AppLayout>
          <Routes>
            <Route path="/" element={<OrdersPage />} />
            <Route path="/catalog" element={<CatalogPage />} />
            <Route path="/warehouse" element={<WarehousePage />} />
            <Route path="/analytics" element={<AnalyticsPage />} />
            <Route path="/delivery" element={<DeliveryPage />} />
          </Routes>
        </AppLayout>
      </Router>
    </ConfigProvider>
  );
}

export default App;
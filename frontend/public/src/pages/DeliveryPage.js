import React from 'react';
import { Card, Typography } from 'antd';

const { Title } = Typography;

const DeliveryPage = () => {
  return (
    <div>
      <Title level={2}>Управление доставкой</Title>
      <Card>
        <p>Страница управления доставками</p>
        <p>Здесь будут инструменты для управления логистикой</p>
      </Card>
    </div>
  );
};

export default DeliveryPage;
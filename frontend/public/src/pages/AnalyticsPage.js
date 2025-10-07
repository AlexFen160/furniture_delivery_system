import React from 'react';
import { Card, Typography } from 'antd';

const { Title } = Typography;

const AnalyticsPage = () => {
  return (
    <div>
      <Title level={2}>Аналитика и отчеты</Title>
      <Card>
        <p>Страница аналитики и отчетности</p>
        <p>Здесь будут графики и отчеты по продажам</p>
      </Card>
    </div>
  );
};

export default AnalyticsPage;
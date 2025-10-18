import React from 'react';
import { Link } from 'react-router-dom';

function Home() {
  const features = [
    {
      title: 'Brain MRI Analysis',
      description: 'Advanced tumor detection using state-of-the-art deep learning',
      link: '/brain-mri',
      icon: '🧠',
    },
    {
      title: 'Chest X-Ray Analysis',
      description: 'Accurate pneumonia detection with attention mechanisms',
      link: '/chest-xray',
      icon: '🫁',
    },
    {
      title: 'Patient Outcome Prediction',
      description: 'Predict mortality risk, length of stay, and readmission probability',
      link: '/patient-outcome',
      icon: '📊',
    },
    {
      title: 'Analytics Dashboard',
      description: 'Comprehensive visualization of healthcare metrics and model performance',
      link: '/dashboard',
      icon: '📈',
    },
  ];

  return (
    <div className="py-12 bg-gray-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="lg:text-center">
          <h2 className="text-base text-indigo-600 font-semibold tracking-wide uppercase">
            Healthcare Analytics Platform
          </h2>
          <p className="mt-2 text-3xl leading-8 font-bold tracking-tight text-gray-900 sm:text-4xl">
            Advanced Medical Image Analysis & Patient Outcome Prediction
          </p>
          <p className="mt-4 max-w-2xl text-xl text-gray-500 lg:mx-auto">
            Leveraging deep learning for accurate disease detection and patient care optimization
          </p>
        </div>

        <div className="mt-10">
          <div className="grid grid-cols-1 gap-8 sm:grid-cols-2 lg:grid-cols-2">
            {features.map((feature) => (
              <Link key={feature.title} to={feature.link}>
                <div className="relative p-6 bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow duration-300">
                  <div>
                    <span className="text-4xl">{feature.icon}</span>
                    <h3 className="mt-4 text-lg leading-6 font-medium text-gray-900">
                      {feature.title}
                    </h3>
                    <p className="mt-2 text-base text-gray-500">
                      {feature.description}
                    </p>
                  </div>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default Home;
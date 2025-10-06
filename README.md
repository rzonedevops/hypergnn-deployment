# HyperGNN Analysis Framework

Advanced hypergraph dynamics for criminal case analysis

## Overview

The HyperGNN Analysis Framework is a comprehensive solution for analyzing complex criminal cases using hypergraph neural networks. This repository contains the deployment configuration for both the frontend and backend components of the framework.

## Architecture

The application consists of two main components:

1. **Frontend**: A modern React application with interactive dashboard, case analysis, and network visualization capabilities.
2. **Backend**: A Flask-based API that provides data retrieval, analysis, and management endpoints.

## Features

- **Interactive Dashboard**: Real-time overview of active cases, analyzed entities, evidence items, and system performance.
- **Advanced Case Analysis**: Dedicated dashboard for in-depth case analysis, including timeline analysis, entity distribution, and key findings.
- **Dynamic Network Visualization**: Interactive hypergraph network visualization powered by D3.js, with smooth animations, zoom/pan controls, and node selection.
- **Comprehensive Reporting**: Generate and export detailed reports, including case summaries, network analysis, and statistical breakdowns.

## Deployment

The application is configured for deployment using the `deployment.yaml` file, which defines the services and their configurations.

### Frontend

The frontend is a static site built with React, Vite, and Tailwind CSS. It connects to the backend API for data retrieval and management.

### Backend

The backend is a Flask application that provides RESTful API endpoints for data retrieval, analysis, and management. It is configured to run with Gunicorn for production deployment.

## Database Integration

The application is integrated with both Neon PostgreSQL and Supabase databases, with optimized schema and performance indexes for efficient data retrieval and analysis.

## Getting Started

1. Clone this repository
2. Deploy the application using the deployment configuration
3. Access the frontend to start analyzing cases

## License

© 2025 RZone DevOps - All Rights Reserved

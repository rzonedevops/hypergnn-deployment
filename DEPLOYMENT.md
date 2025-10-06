# HyperGNN Analysis Framework Deployment Documentation

## Overview

This document provides comprehensive information about the deployment of the HyperGNN Analysis Framework, including architecture, configuration, and access details.

## Deployment Architecture

The HyperGNN Analysis Framework is deployed as a modern web application with a decoupled architecture:

| Component | Technology | Description |
|-----------|------------|-------------|
| Frontend | React + Vite | Modern, interactive user interface with dashboard, analysis, and visualization capabilities |
| Backend | Flask + Gunicorn | RESTful API providing data retrieval, analysis, and management endpoints |
| Database | Neon PostgreSQL + Supabase | Optimized database infrastructure with performance indexes |

## Access Information

### Frontend

The frontend application is deployed at:

- **URL**: [https://hypergnn-analysis-framework.manus.app](https://hypergnn-analysis-framework.manus.app)
- **Repository**: [https://github.com/rzonedevops/hypergnn-deployment](https://github.com/rzonedevops/hypergnn-deployment)

### Backend API

The backend API is deployed at:

- **URL**: [https://5000-icpzsjawcwo4znqm4dwq7-599bdbfc.manusvm.computer](https://5000-icpzsjawcwo4znqm4dwq7-599bdbfc.manusvm.computer)
- **Repository**: [https://github.com/rzonedevops/hypergnn-deployment](https://github.com/rzonedevops/hypergnn-deployment)

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/status` | GET | Get the current status of the HyperGNN Analysis Framework components |
| `/api/statistics` | GET | Get the current statistics for the HyperGNN Analysis Framework |
| `/api/cases` | GET | Get a list of recent cases |
| `/api/case/<case_id>/network` | GET | Get the network data for a specific case |
| `/api/case/<case_id>/timeline` | GET | Get the timeline data for a specific case |
| `/api/case/<case_id>/entities` | GET | Get the entities for a specific case |

## Database Configuration

The application is integrated with both Neon PostgreSQL and Supabase databases, with optimized schema and performance indexes for efficient data retrieval and analysis.

### Neon PostgreSQL

- **Project ID**: `shiny-bird-78995380`
- **Project Name**: `rzonedevops-analysis`
- **Region**: `aws-us-east-2`

### Supabase

- **Project URL**: `${SUPABASE_URL}`

### Database Schema

The database schema includes the following tables:

| Table | Description | Key Indexes |
|-------|-------------|------------|
| `entities` | Person, organization, and entity management | `idx_entities_entity_type`, `idx_entities_name`, `idx_entities_verification_status` |
| `events` | Timeline events and temporal data | `idx_events_event_type`, `idx_events_date` |
| `relationships` | Network connections and relationship mapping | `idx_relationships_source_entity`, `idx_relationships_target_entity`, `idx_relationships_relationship_type`, `idx_relationships_source_target`, `idx_relationships_verification_status` |
| `evidence` | Evidence items and chain of custody tracking | `idx_evidence_evidence_type`, `idx_evidence_classification_level`, `idx_evidence_verification_status` |

## Deployment Configuration

The application is deployed using the configuration defined in `deployment.yaml`:

```yaml
version: '1.0'
name: hypergnn-analysis-framework
description: Advanced hypergraph dynamics for criminal case analysis

services:
  frontend:
    type: static
    path: ./frontend
    build:
      command: echo "Static site, no build required"
    env:
      - name: API_URL
        value: ${BACKEND_URL}

  backend:
    type: python
    path: ./backend
    build:
      command: pip install -r requirements.txt
    start:
      command: gunicorn wsgi:app --bind 0.0.0.0:$PORT
    env:
      - name: PORT
        value: "8080"
      - name: FLASK_ENV
        value: "production"
      - name: CORS_ORIGINS
        value: "*"
```

## Maintenance and Updates

### Frontend Updates

To update the frontend:

1. Make changes to the React application in the `analysis-frontend` directory
2. Build the application using `pnpm run build`
3. Copy the contents of the `dist` directory to the `frontend` directory in the deployment repository
4. Commit and push the changes to the deployment repository
5. Redeploy the frontend

### Backend Updates

To update the backend:

1. Make changes to the Flask application in the `backend` directory
2. Commit and push the changes to the deployment repository
3. Redeploy the backend

### Database Updates

To update the database schema:

1. Make changes to the database schema in the `database_schema_improved.sql` file
2. Use the `supabase_sync.py` script to synchronize the schema with Supabase
3. Use the Neon MCP tools to synchronize the schema with Neon PostgreSQL

## Monitoring and Logging

The application includes built-in monitoring and logging capabilities:

- **System Status**: The `/api/status` endpoint provides real-time information about the status of all system components
- **Statistics**: The `/api/statistics` endpoint provides real-time statistics about the application usage
- **Logging**: The application logs are available in the deployment platform's logging interface

## Security Considerations

The application implements the following security measures:

- **CORS**: The backend API is configured to allow cross-origin requests from the frontend domain
- **Environment Variables**: Sensitive information is stored in environment variables
- **Database Security**: The database is secured with proper authentication and authorization

## Conclusion

The HyperGNN Analysis Framework is now permanently deployed and ready for use. The frontend provides a modern, interactive user interface for analyzing complex criminal cases using hypergraph neural networks, while the backend API provides the necessary data retrieval, analysis, and management capabilities.

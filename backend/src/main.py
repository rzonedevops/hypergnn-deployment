#!/usr/bin/env python3
"""
HyperGNN Analysis Framework Backend API

This Flask application serves as the backend API for the HyperGNN Analysis Framework,
providing endpoints for data retrieval, analysis, and management.
"""

import os
import json
import datetime
from flask import Flask, jsonify, request
from flask_cors import CORS
from enum import Enum

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get the current status of the HyperGNN Analysis Framework components."""
    return jsonify({
        'status': 'online',
        'components': {
            'hypergnn_core': {
                'status': 'operational',
                'version': '1.2.0',
                'uptime': '3d 12h 45m'
            },
            'database': {
                'status': 'connected',
                'type': 'PostgreSQL',
                'version': '17.0'
            },
            'processing_queue': {
                'status': 'active',
                'pending_jobs': 3,
                'completed_jobs': 128
            },
            'api_gateway': {
                'status': 'operational',
                'requests_per_minute': 42,
                'average_response_time': '120ms'
            }
        },
        'timestamp': datetime.datetime.now().isoformat()
    })

@app.route('/api/statistics', methods=['GET'])
def get_statistics():
    """Get the current statistics for the HyperGNN Analysis Framework."""
    return jsonify({
        'active_cases': 24,
        'entities_analyzed': 1847,
        'evidence_items': 3291,
        'processing_time': 2.3,
        'timestamp': datetime.datetime.now().isoformat()
    })

@app.route('/api/cases', methods=['GET'])
def get_cases():
    """Get a list of recent cases."""
    cases = [
        {
            'id': 'CASE-2025-10-001',
            'title': 'Financial Fraud Investigation',
            'status': 'active',
            'priority': 'high',
            'entities': 42,
            'evidence': 78,
            'last_updated': '2025-10-01T14:30:00Z'
        },
        {
            'id': 'CASE-2025-09-015',
            'title': 'Corporate Network Analysis',
            'status': 'active',
            'priority': 'medium',
            'entities': 156,
            'evidence': 203,
            'last_updated': '2025-09-28T09:15:00Z'
        },
        {
            'id': 'CASE-2025-09-012',
            'title': 'Supply Chain Investigation',
            'status': 'active',
            'priority': 'high',
            'entities': 89,
            'evidence': 134,
            'last_updated': '2025-09-25T16:45:00Z'
        },
        {
            'id': 'CASE-2025-09-008',
            'title': 'Regulatory Compliance Review',
            'status': 'completed',
            'priority': 'medium',
            'entities': 67,
            'evidence': 112,
            'last_updated': '2025-09-20T11:30:00Z'
        },
        {
            'id': 'CASE-2025-09-003',
            'title': 'Internal Audit Investigation',
            'status': 'archived',
            'priority': 'low',
            'entities': 34,
            'evidence': 56,
            'last_updated': '2025-09-15T10:00:00Z'
        }
    ]
    return jsonify(cases)

@app.route('/api/case/<case_id>/network', methods=['GET'])
def get_case_network(case_id):
    """Get the network data for a specific case."""
    # This would normally load from the database, but we'll use sample data for now
    nodes = [
        {"id": "e1", "name": "John Smith", "type": "person", "x": 300, "y": 200},
        {"id": "e2", "name": "Jane Doe", "type": "person", "x": 500, "y": 300},
        {"id": "e3", "name": "Acme Corp", "type": "organization", "x": 400, "y": 100},
        {"id": "e4", "name": "Global Industries", "type": "organization", "x": 600, "y": 200},
        {"id": "e5", "name": "Financial Transaction", "type": "event", "x": 350, "y": 400},
        {"id": "e6", "name": "Email Communication", "type": "evidence", "x": 500, "y": 450},
        {"id": "e7", "name": "Meeting", "type": "event", "x": 200, "y": 350},
        {"id": "e8", "name": "Contract", "type": "evidence", "x": 250, "y": 150},
    ]
    
    links = [
        {"source": "e1", "target": "e3", "type": "WORKS_FOR"},
        {"source": "e2", "target": "e4", "type": "WORKS_FOR"},
        {"source": "e1", "target": "e2", "type": "KNOWS"},
        {"source": "e3", "target": "e4", "type": "BUSINESS_WITH"},
        {"source": "e1", "target": "e5", "type": "INVOLVED_IN"},
        {"source": "e2", "target": "e5", "type": "INVOLVED_IN"},
        {"source": "e5", "target": "e6", "type": "HAS_EVIDENCE"},
        {"source": "e1", "target": "e7", "type": "ATTENDED"},
        {"source": "e2", "target": "e7", "type": "ATTENDED"},
        {"source": "e7", "target": "e8", "type": "HAS_EVIDENCE"},
    ]
    
    return jsonify({
        'case_id': case_id,
        'nodes': nodes,
        'links': links
    })

@app.route('/api/case/<case_id>/timeline', methods=['GET'])
def get_case_timeline(case_id):
    """Get the timeline data for a specific case."""
    timeline = [
        {
            'id': 'evt-001',
            'date': '2025-08-01T09:30:00Z',
            'title': 'Initial Transaction',
            'description': 'First suspicious transaction identified',
            'entities': ['e1', 'e3'],
            'evidence': ['e8']
        },
        {
            'id': 'evt-002',
            'date': '2025-08-15T14:00:00Z',
            'title': 'Meeting Between Parties',
            'description': 'Key stakeholders met to discuss partnership',
            'entities': ['e1', 'e2'],
            'evidence': []
        },
        {
            'id': 'evt-003',
            'date': '2025-08-23T11:15:00Z',
            'title': 'Contract Signing',
            'description': 'Official agreement was signed',
            'entities': ['e1', 'e2', 'e3', 'e4'],
            'evidence': ['e8']
        },
        {
            'id': 'evt-004',
            'date': '2025-09-05T16:45:00Z',
            'title': 'Financial Transaction',
            'description': 'Large sum transferred between accounts',
            'entities': ['e3', 'e4'],
            'evidence': ['e5']
        },
        {
            'id': 'evt-005',
            'date': '2025-09-18T10:30:00Z',
            'title': 'Email Communication',
            'description': 'Discussion about transaction details',
            'entities': ['e1', 'e2'],
            'evidence': ['e6']
        }
    ]
    return jsonify(timeline)

@app.route('/api/case/<case_id>/entities', methods=['GET'])
def get_case_entities(case_id):
    """Get the entities for a specific case."""
    entity_types = ['Person', 'Organization', 'Location', 'Account', 'Asset']
    entity_counts = [12, 8, 5, 10, 7]
    
    return jsonify({
        'case_id': case_id,
        'entity_distribution': {
            'types': entity_types,
            'counts': entity_counts
        },
        'total_entities': sum(entity_counts)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

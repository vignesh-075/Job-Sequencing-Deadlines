#!/usr/bin/env python3
"""
Flask web application for Job Sequencing with Deadlines Algorithm Visualizer
Serves the web interface and provides API endpoints for algorithm execution
"""

from flask import Flask, render_template, jsonify, request, send_from_directory
import sys
import os
import time
import json

# Add project paths
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'tests'))

from job import Job
from job_sequencing_basic import JobSequencingBasic
from job_sequencing_optimized import JobSequencingOptimized
from real_world_examples import RealWorldExamples

app = Flask(__name__, 
            template_folder='.',
            static_folder='.',
            static_url_path='')

# Initialize algorithm instances
basic_scheduler = JobSequencingBasic()
optimized_scheduler = JobSequencingOptimized()

@app.route('/')
def index():
    """Serve the main web interface"""
    return send_from_directory('.', 'index.html')

@app.route('/api/schedule/basic', methods=['POST'])
def schedule_basic():
    """API endpoint for basic algorithm scheduling"""
    try:
        data = request.get_json()
        jobs_data = data.get('jobs', [])
        
        # Convert job data to Job objects
        jobs = []
        for job_data in jobs_data:
            job = Job(
                job_id=job_data['id'],
                profit=int(job_data['profit']),
                deadline=int(job_data['deadline'])
            )
            jobs.append(job)
        
        # Measure execution time
        start_time = time.perf_counter()
        scheduled_jobs, total_profit, schedule_sequence = basic_scheduler.schedule_jobs(jobs)
        end_time = time.perf_counter()
        
        execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
        
        # Format response
        response = {
            'algorithm': 'Basic O(n²)',
            'totalProfit': total_profit,
            'scheduledJobs': len(scheduled_jobs),
            'executionTime': round(execution_time, 3),
            'schedule': [
                {
                    'time': slot,
                    'job': {
                        'id': job.job_id,
                        'profit': job.profit,
                        'deadline': job.deadline
                    }
                }
                for slot, job in schedule_sequence
            ],
            'jobStatuses': {
                job.job_id: 'scheduled' if job in scheduled_jobs else 'unscheduled'
                for job in jobs
            }
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/schedule/optimized', methods=['POST'])
def schedule_optimized():
    """API endpoint for optimized algorithm scheduling"""
    try:
        data = request.get_json()
        jobs_data = data.get('jobs', [])
        
        # Convert job data to Job objects
        jobs = []
        for job_data in jobs_data:
            job = Job(
                job_id=job_data['id'],
                profit=int(job_data['profit']),
                deadline=int(job_data['deadline'])
            )
            jobs.append(job)
        
        # Measure execution time
        start_time = time.perf_counter()
        scheduled_jobs, total_profit, schedule_sequence = optimized_scheduler.schedule_jobs(jobs)
        end_time = time.perf_counter()
        
        execution_time = (end_time - start_time) * 1000  # Convert to milliseconds
        
        # Format response
        response = {
            'algorithm': 'Optimized O(n log n)',
            'totalProfit': total_profit,
            'scheduledJobs': len(scheduled_jobs),
            'executionTime': round(execution_time, 3),
            'schedule': [
                {
                    'time': slot,
                    'job': {
                        'id': job.job_id,
                        'profit': job.profit,
                        'deadline': job.deadline
                    }
                }
                for slot, job in schedule_sequence
            ],
            'jobStatuses': {
                job.job_id: 'scheduled' if job in scheduled_jobs else 'unscheduled'
                for job in jobs
            }
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/schedule/compare', methods=['POST'])
def compare_algorithms():
    """API endpoint to compare both algorithms"""
    try:
        data = request.get_json()
        jobs_data = data.get('jobs', [])
        
        # Convert job data to Job objects
        jobs = []
        for job_data in jobs_data:
            job = Job(
                job_id=job_data['id'],
                profit=int(job_data['profit']),
                deadline=int(job_data['deadline'])
            )
            jobs.append(job)
        
        # Run basic algorithm
        start_time = time.perf_counter()
        basic_scheduled, basic_profit, basic_schedule = basic_scheduler.schedule_jobs([job for job in jobs])
        basic_time = (time.perf_counter() - start_time) * 1000
        
        # Run optimized algorithm
        start_time = time.perf_counter()
        opt_scheduled, opt_profit, opt_schedule = optimized_scheduler.schedule_jobs([job for job in jobs])
        opt_time = (time.perf_counter() - start_time) * 1000
        
        # Format response
        response = {
            'basic': {
                'algorithm': 'Basic O(n²)',
                'totalProfit': basic_profit,
                'scheduledJobs': len(basic_scheduled),
                'executionTime': round(basic_time, 3),
                'schedule': [
                    {
                        'time': slot,
                        'job': {
                            'id': job.job_id,
                            'profit': job.profit,
                            'deadline': job.deadline
                        }
                    }
                    for slot, job in basic_schedule
                ]
            },
            'optimized': {
                'algorithm': 'Optimized O(n log n)',
                'totalProfit': opt_profit,
                'scheduledJobs': len(opt_scheduled),
                'executionTime': round(opt_time, 3),
                'schedule': [
                    {
                        'time': slot,
                        'job': {
                            'id': job.job_id,
                            'profit': job.profit,
                            'deadline': job.deadline
                        }
                    }
                    for slot, job in opt_schedule
                ]
            },
            'speedup': round(basic_time / opt_time if opt_time > 0 else 1, 2),
            'jobStatuses': {
                job.job_id: 'scheduled' if job in opt_scheduled else 'unscheduled'
                for job in jobs
            }
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/presets/<preset_name>')
def get_preset(preset_name):
    """API endpoint to get predefined job sets"""
    try:
        presets = {
            'amazon': RealWorldExamples.amazon_flash_sale(),
            'flipkart': RealWorldExamples.flipkart_big_billion_days(),
            'aws': RealWorldExamples.aws_lambda_scheduling(),
            'manufacturing': RealWorldExamples.manufacturing_plant(),
            'delivery': RealWorldExamples.delivery_service_optimization()
        }
        
        if preset_name not in presets:
            return jsonify({'error': 'Preset not found'}), 404
        
        jobs = presets[preset_name]
        jobs_data = [
            {
                'id': job.job_id,
                'profit': job.profit,
                'deadline': job.deadline
            }
            for job in jobs
        ]
        
        return jsonify({
            'name': preset_name,
            'jobs': jobs_data,
            'count': len(jobs_data)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/api/performance/analysis')
def performance_analysis():
    """API endpoint for performance analysis data"""
    try:
        # Generate performance data for different input sizes
        input_sizes = [10, 25, 50, 100, 200, 500]
        basic_times = []
        optimized_times = []
        
        for size in input_sizes:
            # Generate random jobs for testing
            import random
            test_jobs = []
            for i in range(size):
                job = Job(
                    job_id=f"T{i+1}",
                    profit=random.randint(100, 1000),
                    deadline=random.randint(1, min(size//2 + 1, 10))
                )
                test_jobs.append(job)
            
            # Measure basic algorithm
            start_time = time.perf_counter()
            basic_scheduler.schedule_jobs([job for job in test_jobs])
            basic_time = (time.perf_counter() - start_time) * 1000
            basic_times.append(round(basic_time, 3))
            
            # Measure optimized algorithm
            start_time = time.perf_counter()
            optimized_scheduler.schedule_jobs([job for job in test_jobs])
            opt_time = (time.perf_counter() - start_time) * 1000
            optimized_times.append(round(opt_time, 3))
        
        return jsonify({
            'inputSizes': input_sizes,
            'basicTimes': basic_times,
            'optimizedTimes': optimized_times,
            'averageSpeedup': round(sum(b/o for b, o in zip(basic_times, optimized_times) if o > 0) / len(basic_times), 2)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("🚀 Starting Job Sequencing Algorithm Visualizer")
    print("=" * 60)
    print("🌐 Web Interface: http://localhost:5000")
    print("📊 Algorithm Visualizer with Real-time Comparison")
    print("🎯 Real-world Scenarios: Amazon, Flipkart, AWS, Manufacturing")
    print("⚡ Performance Analysis and Interactive Learning")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)

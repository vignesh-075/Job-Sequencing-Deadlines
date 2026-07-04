// Global variables
let jobs = [];
let currentAlgorithm = null;
let performanceChart = null;

// Job class
class Job {
    constructor(id, profit, deadline) {
        this.id = id;
        this.profit = parseInt(profit);
        this.deadline = parseInt(deadline);
        this.status = 'pending';
        this.scheduledTime = null;
    }

    toString() {
        return `Job ${this.id}: Profit=$${this.profit}, Deadline=${this.deadline}`;
    }
}

// Algorithm implementations
class JobSequencingBasic {
    schedule(jobs) {
        const startTime = performance.now();
        
        if (!jobs || jobs.length === 0) {
            return { scheduledJobs: [], totalProfit: 0, schedule: [], executionTime: 0 };
        }

        // Sort jobs by profit in descending order
        const sortedJobs = [...jobs].sort((a, b) => b.profit - a.profit);
        
        // Find maximum deadline
        const maxDeadline = Math.max(...jobs.map(job => job.deadline));
        
        // Initialize time slots (1-indexed, 0 means free)
        const timeSlots = new Array(maxDeadline + 1).fill(0);
        const scheduledJobs = [];
        let totalProfit = 0;

        // Schedule each job in the latest available slot before its deadline
        for (const job of sortedJobs) {
            // Find the latest available slot before or at the deadline
            for (let slot = Math.min(job.deadline, maxDeadline); slot >= 1; slot--) {
                if (timeSlots[slot] === 0) { // Slot is free
                    timeSlots[slot] = job.id;
                    job.scheduledTime = slot;
                    job.status = 'scheduled';
                    scheduledJobs.push(job);
                    totalProfit += job.profit;
                    break;
                }
            }
        }

        // Mark unscheduled jobs
        jobs.forEach(job => {
            if (!scheduledJobs.includes(job)) {
                job.status = 'unscheduled';
            }
        });

        // Create schedule sequence
        const schedule = [];
        for (let i = 1; i < timeSlots.length; i++) {
            if (timeSlots[i] !== 0) {
                const job = jobs.find(j => j.id === timeSlots[i]);
                schedule.push({ time: i, job: job });
            }
        }

        const endTime = performance.now();
        const executionTime = endTime - startTime;

        return {
            scheduledJobs,
            totalProfit,
            schedule,
            executionTime,
            algorithm: 'Basic O(n²)'
        };
    }
}

class JobSequencingOptimized {
    schedule(jobs) {
        const startTime = performance.now();
        
        if (!jobs || jobs.length === 0) {
            return { scheduledJobs: [], totalProfit: 0, schedule: [], executionTime: 0 };
        }

        // Sort jobs by profit in descending order
        const sortedJobs = [...jobs].sort((a, b) => b.profit - a.profit);
        
        // Find maximum deadline
        const maxDeadline = Math.max(...jobs.map(job => job.deadline));
        
        // Union-Find data structure for efficient slot finding
        const parent = new Array(maxDeadline + 1);
        for (let i = 0; i <= maxDeadline; i++) {
            parent[i] = i;
        }

        const find = (x) => {
            if (parent[x] !== x) {
                parent[x] = find(parent[x]); // Path compression
            }
            return parent[x];
        };

        const scheduledJobs = [];
        let totalProfit = 0;
        const timeSlots = new Array(maxDeadline + 1).fill(0);

        // Schedule each job
        for (const job of sortedJobs) {
            const availableSlot = find(Math.min(job.deadline, maxDeadline));
            
            if (availableSlot > 0) {
                // Schedule the job
                timeSlots[availableSlot] = job.id;
                job.scheduledTime = availableSlot;
                job.status = 'scheduled';
                scheduledJobs.push(job);
                totalProfit += job.profit;
                
                // Update parent to point to the next available slot
                parent[availableSlot] = find(availableSlot - 1);
            }
        }

        // Mark unscheduled jobs
        jobs.forEach(job => {
            if (!scheduledJobs.includes(job)) {
                job.status = 'unscheduled';
            }
        });

        // Create schedule sequence
        const schedule = [];
        for (let i = 1; i < timeSlots.length; i++) {
            if (timeSlots[i] !== 0) {
                const job = jobs.find(j => j.id === timeSlots[i]);
                schedule.push({ time: i, job: job });
            }
        }

        const endTime = performance.now();
        const executionTime = endTime - startTime;

        return {
            scheduledJobs,
            totalProfit,
            schedule,
            executionTime,
            algorithm: 'Optimized O(n log n)'
        };
    }
}

// Initialize algorithms
const basicAlgorithm = new JobSequencingBasic();
const optimizedAlgorithm = new JobSequencingOptimized();

// DOM manipulation functions
function initializeApp() {
    setupEventListeners();
    loadPreset('amazon'); // Load default preset
    updateJobsTable();
}

function setupEventListeners() {
    // Tab navigation
    document.querySelectorAll('.nav-tab').forEach(tab => {
        tab.addEventListener('click', () => switchTab(tab.dataset.tab));
    });

    // Enter key support for job input
    document.getElementById('jobId').addEventListener('keypress', handleEnterKey);
    document.getElementById('jobProfit').addEventListener('keypress', handleEnterKey);
    document.getElementById('jobDeadline').addEventListener('keypress', handleEnterKey);
}

function handleEnterKey(event) {
    if (event.key === 'Enter') {
        addJob();
    }
}

function switchTab(tabName) {
    // Update tab buttons
    document.querySelectorAll('.nav-tab').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');

    // Update tab content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    document.getElementById(tabName).classList.add('active');

    // Initialize specific tab content
    if (tabName === 'comparison') {
        initializePerformanceChart();
    }
}

function addJob() {
    const jobId = document.getElementById('jobId').value.trim();
    const jobProfit = document.getElementById('jobProfit').value.trim();
    const jobDeadline = document.getElementById('jobDeadline').value.trim();

    // Validation
    if (!jobId || !jobProfit || !jobDeadline) {
        showMessage('Please fill in all job details', 'error');
        return;
    }

    if (parseInt(jobProfit) <= 0) {
        showMessage('Profit must be greater than 0', 'error');
        return;
    }

    if (parseInt(jobDeadline) <= 0) {
        showMessage('Deadline must be greater than 0', 'error');
        return;
    }

    // Check for duplicate job ID
    if (jobs.find(job => job.id === jobId)) {
        showMessage('Job ID already exists', 'error');
        return;
    }

    // Add job
    const newJob = new Job(jobId, jobProfit, jobDeadline);
    jobs.push(newJob);

    // Clear inputs
    document.getElementById('jobId').value = '';
    document.getElementById('jobProfit').value = '';
    document.getElementById('jobDeadline').value = '';

    // Update display
    updateJobsTable();
    clearResults();
    showMessage(`Job ${jobId} added successfully`, 'success');
}

function removeJob(jobId) {
    jobs = jobs.filter(job => job.id !== jobId);
    updateJobsTable();
    clearResults();
    showMessage(`Job ${jobId} removed`, 'info');
}

function updateJobsTable() {
    const tbody = document.getElementById('jobsTableBody');
    tbody.innerHTML = '';

    if (jobs.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: #64748b;">No jobs added yet</td></tr>';
        return;
    }

    jobs.forEach(job => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td><strong>${job.id}</strong></td>
            <td>$${job.profit.toLocaleString()}</td>
            <td>${job.deadline}</td>
            <td><span class="status-badge status-${job.status}">${job.status}</span></td>
            <td><button class="btn btn-remove" onclick="removeJob('${job.id}')">Remove</button></td>
        `;
        tbody.appendChild(row);
    });
}

function loadPreset(presetName) {
    jobs = []; // Clear existing jobs

    switch (presetName) {
        case 'amazon':
            jobs = [
                new Job('A1', 500, 2),
                new Job('A2', 300, 1),
                new Job('A3', 800, 3),
                new Job('A4', 200, 1),
                new Job('A5', 600, 2),
                new Job('A6', 400, 3),
                new Job('A7', 700, 4),
                new Job('A8', 350, 2)
            ];
            break;
        case 'flipkart':
            jobs = [
                new Job('F1', 600, 3),
                new Job('F2', 400, 2),
                new Job('F3', 900, 4),
                new Job('F4', 300, 1),
                new Job('F5', 750, 3),
                new Job('F6', 500, 2),
                new Job('F7', 650, 4),
                new Job('F8', 450, 3),
                new Job('F9', 550, 2),
                new Job('F10', 800, 4)
            ];
            break;
        case 'aws':
            jobs = [
                new Job('L1', 400, 2),
                new Job('L2', 600, 3),
                new Job('L3', 300, 1),
                new Job('L4', 500, 2),
                new Job('L5', 700, 4),
                new Job('L6', 350, 2)
            ];
            break;
        case 'manufacturing':
            jobs = [
                new Job('M1', 800, 4),
                new Job('M2', 600, 3),
                new Job('M3', 400, 2),
                new Job('M4', 700, 3),
                new Job('M5', 500, 2),
                new Job('M6', 900, 5),
                new Job('M7', 300, 1)
            ];
            break;
        case 'delivery':
            jobs = [
                new Job('D1', 350, 2),
                new Job('D2', 450, 3),
                new Job('D3', 600, 4),
                new Job('D4', 300, 1),
                new Job('D5', 500, 3),
                new Job('D6', 400, 2),
                new Job('D7', 550, 4),
                new Job('D8', 650, 5),
                new Job('D9', 250, 1)
            ];
            break;
        case 'custom':
            // Generate random jobs
            const jobCount = Math.floor(Math.random() * 8) + 5; // 5-12 jobs
            for (let i = 1; i <= jobCount; i++) {
                const profit = Math.floor(Math.random() * 800) + 200; // 200-1000
                const deadline = Math.floor(Math.random() * 5) + 1; // 1-5
                jobs.push(new Job(`R${i}`, profit, deadline));
            }
            break;
    }

    updateJobsTable();
    clearResults();
    showMessage(`Loaded ${presetName} scenario with ${jobs.length} jobs`, 'success');
}

function runBasicAlgorithm() {
    if (jobs.length === 0) {
        showMessage('Please add some jobs first', 'error');
        return;
    }

    // Reset job statuses
    jobs.forEach(job => {
        job.status = 'pending';
        job.scheduledTime = null;
    });

    const result = basicAlgorithm.schedule(jobs);
    displayResults(result, 'basic');
    visualizeSchedule(result.schedule);
    updateJobsTable();
    
    showMessage(`Basic algorithm completed in ${result.executionTime.toFixed(2)}ms`, 'success');
}

function runOptimizedAlgorithm() {
    if (jobs.length === 0) {
        showMessage('Please add some jobs first', 'error');
        return;
    }

    // Reset job statuses
    jobs.forEach(job => {
        job.status = 'pending';
        job.scheduledTime = null;
    });

    const result = optimizedAlgorithm.schedule(jobs);
    displayResults(result, 'optimized');
    visualizeSchedule(result.schedule);
    updateJobsTable();
    
    showMessage(`Optimized algorithm completed in ${result.executionTime.toFixed(2)}ms`, 'success');
}

function compareAlgorithms() {
    if (jobs.length === 0) {
        showMessage('Please add some jobs first', 'error');
        return;
    }

    // Run both algorithms
    const basicResult = basicAlgorithm.schedule([...jobs]);
    const optimizedResult = optimizedAlgorithm.schedule([...jobs]);

    // Display both results
    displayResults(basicResult, 'basic');
    displayResults(optimizedResult, 'optimized');
    
    // Use optimized result for visualization (they should be the same)
    visualizeSchedule(optimizedResult.schedule);
    
    // Update jobs table with optimized result
    jobs.forEach(job => {
        const optimizedJob = optimizedResult.scheduledJobs.find(j => j.id === job.id);
        if (optimizedJob) {
            job.status = 'scheduled';
            job.scheduledTime = optimizedJob.scheduledTime;
        } else {
            job.status = 'unscheduled';
        }
    });
    updateJobsTable();

    // Show comparison message
    const speedup = (basicResult.executionTime / optimizedResult.executionTime).toFixed(2);
    showMessage(`Comparison complete! Optimized algorithm is ${speedup}x faster`, 'success');
}

function displayResults(result, algorithmType) {
    const profitElement = document.getElementById(`${algorithmType}Profit`);
    const jobsElement = document.getElementById(`${algorithmType}Jobs`);
    const timeElement = document.getElementById(`${algorithmType}Time`);

    profitElement.textContent = `$${result.totalProfit.toLocaleString()}`;
    jobsElement.textContent = result.scheduledJobs.length;
    timeElement.textContent = `${result.executionTime.toFixed(2)}ms`;

    // Add animation
    [profitElement, jobsElement, timeElement].forEach(element => {
        element.style.animation = 'none';
        element.offsetHeight; // Trigger reflow
        element.style.animation = 'pulse 0.5s ease-in-out';
    });
}

function visualizeSchedule(schedule) {
    const container = document.getElementById('timelineContainer');
    
    if (schedule.length === 0) {
        container.innerHTML = '<div style="text-align: center; color: #64748b; padding: 40px;">No jobs scheduled</div>';
        return;
    }

    // Find max time slot
    const maxTime = Math.max(...schedule.map(s => s.time));
    
    // Create timeline
    let timelineHTML = '<div class="timeline">';
    
    for (let i = 1; i <= maxTime; i++) {
        const scheduledJob = schedule.find(s => s.time === i);
        
        if (scheduledJob) {
            timelineHTML += `
                <div class="time-slot occupied">
                    <div class="time-slot-label">Time ${i}</div>
                    <div class="time-slot-job">${scheduledJob.job.id}</div>
                    <div class="time-slot-profit">$${scheduledJob.job.profit}</div>
                </div>
            `;
        } else {
            timelineHTML += `
                <div class="time-slot empty">
                    <div class="time-slot-label">Time ${i}</div>
                    <div class="time-slot-job">Empty</div>
                </div>
            `;
        }
    }
    
    timelineHTML += '</div>';
    container.innerHTML = timelineHTML;
}

function clearAll() {
    jobs = [];
    updateJobsTable();
    clearResults();
    document.getElementById('timelineContainer').innerHTML = '<div style="text-align: center; color: #64748b; padding: 40px;">No visualization available</div>';
    showMessage('All jobs cleared', 'info');
}

function clearResults() {
    ['basic', 'optimized'].forEach(type => {
        document.getElementById(`${type}Profit`).textContent = '$0';
        document.getElementById(`${type}Jobs`).textContent = '0';
        document.getElementById(`${type}Time`).textContent = '0ms';
    });
}

function loadScenario(scenarioName) {
    // Switch to visualizer tab
    switchTab('visualizer');
    
    // Load the preset
    loadPreset(scenarioName);
    
    // Automatically run comparison
    setTimeout(() => {
        compareAlgorithms();
    }, 500);
}

function showMessage(text, type) {
    // Remove existing messages
    const existingMessages = document.querySelectorAll('.message');
    existingMessages.forEach(msg => msg.remove());

    // Create new message
    const message = document.createElement('div');
    message.className = `message message-${type}`;
    
    const icon = type === 'success' ? 'fas fa-check-circle' : 
                 type === 'error' ? 'fas fa-exclamation-circle' : 
                 'fas fa-info-circle';
    
    message.innerHTML = `<i class="${icon}"></i> ${text}`;
    
    // Insert after header
    const header = document.querySelector('.header');
    header.insertAdjacentElement('afterend', message);
    
    // Auto remove after 3 seconds
    setTimeout(() => {
        message.remove();
    }, 3000);
}

function initializePerformanceChart() {
    const ctx = document.getElementById('performanceChart');
    if (!ctx) return;

    // Destroy existing chart
    if (performanceChart) {
        performanceChart.destroy();
    }

    // Smaller, more focused data for better visualization
    const inputSizes = [10, 25, 50, 100, 200];
    const basicTimes = inputSizes.map(n => n * n * 0.0008); // O(n²) - slightly adjusted for better visibility
    const optimizedTimes = inputSizes.map(n => n * Math.log2(n) * 0.002); // O(n log n)

    performanceChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: inputSizes,
            datasets: [{
                label: 'Basic O(n²) - Slower',
                data: basicTimes,
                borderColor: '#ef4444',
                backgroundColor: 'rgba(239, 68, 68, 0.1)',
                borderWidth: 3,
                fill: true,
                tension: 0.4
            }, {
                label: 'Optimized O(n log n) - Faster',
                data: optimizedTimes,
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.1)',
                borderWidth: 3,
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'Performance: Why Optimized Algorithm Wins',
                    font: {
                        size: 14,
                        weight: 'bold'
                    }
                },
                legend: {
                    position: 'top',
                    labels: {
                        usePointStyle: true,
                        font: {
                            size: 12
                        }
                    }
                }
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: 'Number of Jobs',
                        font: {
                            size: 12
                        }
                    },
                    grid: {
                        display: false
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: 'Time (ms)',
                        font: {
                            size: 12
                        }
                    },
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(0,0,0,0.1)'
                    }
                }
            },
            interaction: {
                intersect: false,
                mode: 'index'
            },
            elements: {
                point: {
                    radius: 4,
                    hoverRadius: 6
                }
            }
        }
    });
}

// Initialize the application when DOM is loaded
document.addEventListener('DOMContentLoaded', initializeApp);

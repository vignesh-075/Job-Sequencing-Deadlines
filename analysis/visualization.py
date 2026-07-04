import sys
import os
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from tabulate import tabulate
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from job import Job
from job_sequencing_basic import JobSequencingBasic
from job_sequencing_optimized import JobSequencingOptimized

class JobSchedulingVisualizer:
    """
    Visualization tools for Job Sequencing with Deadlines.
    """
    
    def __init__(self):
        self.basic_scheduler = JobSequencingBasic()
        self.optimized_scheduler = JobSequencingOptimized()
        
        # Set style for better plots
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
    
    def visualize_job_schedule(self, jobs, title="Job Schedule"):
        """Create a Gantt chart visualization of job scheduling."""
        scheduled_jobs, total_profit, schedule_sequence = self.optimized_scheduler.schedule_jobs(jobs)
        
        if not schedule_sequence:
            print("No jobs scheduled - cannot create visualization")
            return
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Gantt Chart
        colors = plt.cm.Set3(np.linspace(0, 1, len(schedule_sequence)))
        
        for i, (slot, job) in enumerate(schedule_sequence):
            ax1.barh(i, 1, left=slot-1, height=0.6, 
                    color=colors[i], alpha=0.8, 
                    label=f"{job.job_id} (${job.profit})")
            ax1.text(slot-0.5, i, f"{job.job_id}\n${job.profit}", 
                    ha='center', va='center', fontsize=8, fontweight='bold')
        
        ax1.set_xlabel('Time Slots')
        ax1.set_ylabel('Scheduled Jobs')
        ax1.set_title(f'{title} - Gantt Chart\nTotal Profit: ${total_profit:,}')
        ax1.grid(True, alpha=0.3)
        ax1.set_xlim(0, max(job.deadline for job in jobs) + 1)
        
        # Profit vs Deadline scatter plot
        scheduled_ids = [job.job_id for job in scheduled_jobs]
        scheduled_x = [job.deadline for job in jobs if job.job_id in scheduled_ids]
        scheduled_y = [job.profit for job in jobs if job.job_id in scheduled_ids]
        unscheduled_x = [job.deadline for job in jobs if job.job_id not in scheduled_ids]
        unscheduled_y = [job.profit for job in jobs if job.job_id not in scheduled_ids]
        
        ax2.scatter(scheduled_x, scheduled_y, c='green', s=100, alpha=0.7, label='Scheduled')
        ax2.scatter(unscheduled_x, unscheduled_y, c='red', s=100, alpha=0.7, label='Unscheduled')
        
        for job in jobs:
            color = 'green' if job.job_id in scheduled_ids else 'red'
            ax2.annotate(job.job_id, (job.deadline, job.profit), 
                        xytext=(5, 5), textcoords='offset points', fontsize=8)
        
        ax2.set_xlabel('Deadline')
        ax2.set_ylabel('Profit ($)')
        ax2.set_title('Job Distribution: Profit vs Deadline')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        return fig
    
    def compare_algorithms_visualization(self, jobs, title="Algorithm Comparison"):
        """Compare basic and optimized algorithms visually."""
        basic_jobs, basic_profit, basic_sequence = self.basic_scheduler.schedule_jobs(jobs)
        opt_jobs, opt_profit, opt_sequence = self.optimized_scheduler.schedule_jobs(jobs)
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # Basic Algorithm Gantt Chart
        if basic_sequence:
            colors = plt.cm.Set3(np.linspace(0, 1, len(basic_sequence)))
            for i, (slot, job) in enumerate(basic_sequence):
                ax1.barh(i, 1, left=slot-1, height=0.6, color=colors[i], alpha=0.8)
                ax1.text(slot-0.5, i, f"{job.job_id}", ha='center', va='center', fontsize=8)
        
        ax1.set_title(f'Basic Algorithm O(n²)\nProfit: ${basic_profit:,}')
        ax1.set_xlabel('Time Slots')
        ax1.set_ylabel('Jobs')
        ax1.grid(True, alpha=0.3)
        
        # Optimized Algorithm Gantt Chart
        if opt_sequence:
            colors = plt.cm.Set3(np.linspace(0, 1, len(opt_sequence)))
            for i, (slot, job) in enumerate(opt_sequence):
                ax2.barh(i, 1, left=slot-1, height=0.6, color=colors[i], alpha=0.8)
                ax2.text(slot-0.5, i, f"{job.job_id}", ha='center', va='center', fontsize=8)
        
        ax2.set_title(f'Optimized Algorithm O(n log n)\nProfit: ${opt_profit:,}')
        ax2.set_xlabel('Time Slots')
        ax2.set_ylabel('Jobs')
        ax2.grid(True, alpha=0.3)
        
        # Profit Comparison Bar Chart
        algorithms = ['Basic O(n²)', 'Optimized O(n log n)']
        profits = [basic_profit, opt_profit]
        colors = ['lightcoral', 'lightgreen']
        
        bars = ax3.bar(algorithms, profits, color=colors, alpha=0.7)
        ax3.set_title('Profit Comparison')
        ax3.set_ylabel('Total Profit ($)')
        
        # Add value labels on bars
        for bar, profit in zip(bars, profits):
            height = bar.get_height()
            ax3.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                    f'${profit:,}', ha='center', va='bottom', fontweight='bold')
        
        # Jobs Scheduled Comparison
        jobs_scheduled = [len(basic_jobs), len(opt_jobs)]
        bars = ax4.bar(algorithms, jobs_scheduled, color=colors, alpha=0.7)
        ax4.set_title('Jobs Scheduled Comparison')
        ax4.set_ylabel('Number of Jobs')
        
        # Add value labels on bars
        for bar, count in zip(bars, jobs_scheduled):
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                    f'{count}', ha='center', va='bottom', fontweight='bold')
        
        plt.suptitle(f'{title}', fontsize=16, fontweight='bold')
        plt.tight_layout()
        return fig
    
    def create_performance_chart(self, performance_results):
        """Create performance comparison chart."""
        if not performance_results:
            return None
        
        sizes = [r['size'] for r in performance_results]
        basic_times = [r['basic_time'] for r in performance_results]
        opt_times = [r['opt_time'] for r in performance_results]
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Execution Time Comparison
        ax1.plot(sizes, basic_times, 'o-', label='Basic O(n²)', linewidth=2, markersize=8)
        ax1.plot(sizes, opt_times, 's-', label='Optimized O(n log n)', linewidth=2, markersize=8)
        ax1.set_xlabel('Input Size (n)')
        ax1.set_ylabel('Execution Time (seconds)')
        ax1.set_title('Algorithm Performance Comparison')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        ax1.set_yscale('log')
        
        # Speedup Chart
        speedups = [r['speedup'] for r in performance_results if r['speedup'] != float('inf')]
        speedup_sizes = [r['size'] for r in performance_results if r['speedup'] != float('inf')]
        
        ax2.bar(speedup_sizes, speedups, alpha=0.7, color='green')
        ax2.set_xlabel('Input Size (n)')
        ax2.set_ylabel('Speedup Factor')
        ax2.set_title('Optimization Speedup')
        ax2.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for size, speedup in zip(speedup_sizes, speedups):
            ax2.text(size, speedup + speedup*0.01, f'{speedup:.1f}x', 
                    ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        return fig
    
    def print_detailed_schedule_table(self, jobs, algorithm_name="Optimized"):
        """Print a detailed schedule table."""
        if algorithm_name == "Basic":
            scheduled_jobs, total_profit, schedule_sequence = self.basic_scheduler.schedule_jobs(jobs)
        else:
            scheduled_jobs, total_profit, schedule_sequence = self.optimized_scheduler.schedule_jobs(jobs)
        
        print(f"\n📋 DETAILED SCHEDULE TABLE ({algorithm_name} Algorithm)")
        print("=" * 70)
        
        # Scheduled jobs table
        if schedule_sequence:
            headers = ["Time Slot", "Job ID", "Profit ($)", "Deadline", "Status"]
            table_data = []
            
            for slot, job in schedule_sequence:
                table_data.append([slot, job.job_id, f"{job.profit:,}", job.deadline, "✅ Scheduled"])
            
            print(tabulate(table_data, headers=headers, tablefmt="grid"))
        
        # Unscheduled jobs
        unscheduled = [job for job in jobs if job not in scheduled_jobs]
        if unscheduled:
            print(f"\n❌ UNSCHEDULED JOBS ({len(unscheduled)} jobs):")
            unscheduled_data = []
            for job in unscheduled:
                unscheduled_data.append(["-", job.job_id, f"{job.profit:,}", job.deadline, "❌ Missed"])
            
            print(tabulate(unscheduled_data, headers=headers, tablefmt="grid"))
        
        print(f"\n💰 SUMMARY:")
        print(f"   Total Jobs: {len(jobs)}")
        print(f"   Scheduled: {len(scheduled_jobs)}")
        print(f"   Unscheduled: {len(unscheduled)}")
        print(f"   Total Profit: ${total_profit:,}")
        print(f"   Success Rate: {len(scheduled_jobs)/len(jobs)*100:.1f}%")
        print("=" * 70)

def save_all_visualizations(jobs, scenario_name="Test"):
    """Save all visualizations to files."""
    visualizer = JobSchedulingVisualizer()
    
    # Create output directory
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'output')
    os.makedirs(output_dir, exist_ok=True)
    
    # Job schedule visualization
    fig1 = visualizer.visualize_job_schedule(jobs, f"{scenario_name} Job Schedule")
    fig1.savefig(os.path.join(output_dir, f'{scenario_name}_schedule.png'), dpi=300, bbox_inches='tight')
    
    # Algorithm comparison
    fig2 = visualizer.compare_algorithms_visualization(jobs, f"{scenario_name} Algorithm Comparison")
    fig2.savefig(os.path.join(output_dir, f'{scenario_name}_comparison.png'), dpi=300, bbox_inches='tight')
    
    plt.close('all')
    print(f"📊 Visualizations saved to: {output_dir}")

if __name__ == "__main__":
    # Example usage
    from real_world_examples import RealWorldExamples
    
    # Get Amazon example
    jobs = RealWorldExamples.amazon_flash_sale()
    
    visualizer = JobSchedulingVisualizer()
    visualizer.print_detailed_schedule_table(jobs)
    
    # Create and show visualizations
    fig1 = visualizer.visualize_job_schedule(jobs, "Amazon Flash Sale")
    fig2 = visualizer.compare_algorithms_visualization(jobs, "Amazon Flash Sale")
    
    plt.show()

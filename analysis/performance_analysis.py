import sys
import os
import time
import random
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from job import Job
from job_sequencing_basic import JobSequencingBasic
from job_sequencing_optimized import JobSequencingOptimized

class PerformanceAnalysis:
    """
    Performance analysis and comparison between basic and optimized algorithms.
    """
    
    def __init__(self):
        self.basic_scheduler = JobSequencingBasic()
        self.optimized_scheduler = JobSequencingOptimized()
    
    def generate_random_jobs(self, n, max_profit=1000, max_deadline=10):
        """Generate random jobs for performance testing."""
        jobs = []
        for i in range(n):
            profit = random.randint(50, max_profit)
            deadline = random.randint(1, max_deadline)
            jobs.append(Job(f"JOB{i+1:03d}", profit, deadline))
        return jobs
    
    def measure_execution_time(self, algorithm, jobs):
        """Measure execution time of an algorithm."""
        start_time = time.time()
        scheduled_jobs, total_profit, _ = algorithm.schedule_jobs(jobs)
        end_time = time.time()
        return end_time - start_time, len(scheduled_jobs), total_profit
    
    def run_performance_comparison(self, sizes=[10, 20, 50, 100, 200, 500]):
        """Run performance comparison for different input sizes."""
        print("⚡ PERFORMANCE ANALYSIS")
        print("=" * 80)
        print(f"{'Size':<8} {'Basic O(n²)':<15} {'Optimized O(n log n)':<20} {'Speedup':<10} {'Profit Match':<12}")
        print("-" * 80)
        
        results = []
        
        for size in sizes:
            # Generate random test data
            jobs = self.generate_random_jobs(size, max_profit=1000, max_deadline=min(size//2, 20))
            
            # Measure basic algorithm
            basic_time, basic_jobs, basic_profit = self.measure_execution_time(
                self.basic_scheduler, jobs
            )
            
            # Measure optimized algorithm
            opt_time, opt_jobs, opt_profit = self.measure_execution_time(
                self.optimized_scheduler, jobs
            )
            
            # Calculate speedup
            speedup = basic_time / opt_time if opt_time > 0 else float('inf')
            profit_match = "✅ Yes" if basic_profit == opt_profit else "❌ No"
            
            print(f"{size:<8} {basic_time:.6f}s{'':<6} {opt_time:.6f}s{'':<11} {speedup:.2f}x{'':<5} {profit_match:<12}")
            
            results.append({
                'size': size,
                'basic_time': basic_time,
                'opt_time': opt_time,
                'speedup': speedup,
                'basic_profit': basic_profit,
                'opt_profit': opt_profit,
                'profit_match': basic_profit == opt_profit
            })
        
        print("-" * 80)
        return results
    
    def complexity_analysis(self):
        """Analyze and explain time complexity."""
        print("\n📊 COMPLEXITY ANALYSIS")
        print("=" * 60)
        print("BASIC ALGORITHM (O(n²)):")
        print("  • Sort jobs by profit: O(n log n)")
        print("  • For each job, find available slot: O(n)")
        print("  • Total: O(n) × O(n) = O(n²)")
        print()
        print("OPTIMIZED ALGORITHM (O(n log n)):")
        print("  • Sort jobs by profit: O(n log n)")
        print("  • Union-Find operations: O(α(n)) ≈ O(1)")
        print("  • Total: O(n log n) + n × O(1) = O(n log n)")
        print()
        print("SPACE COMPLEXITY:")
        print("  • Basic: O(n) for time slots array")
        print("  • Optimized: O(n) for Union-Find structure")
        print("=" * 60)
    
    def algorithm_comparison_summary(self, results):
        """Provide summary of algorithm comparison."""
        if not results:
            return
        
        avg_speedup = sum(r['speedup'] for r in results if r['speedup'] != float('inf')) / len(results)
        all_match = all(r['profit_match'] for r in results)
        
        print(f"\n🎯 PERFORMANCE SUMMARY")
        print("=" * 50)
        print(f"Average Speedup: {avg_speedup:.2f}x")
        print(f"Profit Consistency: {'✅ Perfect' if all_match else '❌ Issues detected'}")
        print(f"Recommended Algorithm: {'Optimized (O(n log n))' if avg_speedup > 1.5 else 'Either'}")
        print()
        print("WHEN TO USE EACH:")
        print("• Basic Algorithm: Small datasets (n < 50), educational purposes")
        print("• Optimized Algorithm: Large datasets, production systems")
        print("=" * 50)

def run_full_analysis():
    """Run complete performance analysis."""
    analyzer = PerformanceAnalysis()
    
    # Set seed for reproducible results
    random.seed(42)
    
    # Run performance comparison
    results = analyzer.run_performance_comparison()
    
    # Show complexity analysis
    analyzer.complexity_analysis()
    
    # Show summary
    analyzer.algorithm_comparison_summary(results)
    
    return results

if __name__ == "__main__":
    run_full_analysis()

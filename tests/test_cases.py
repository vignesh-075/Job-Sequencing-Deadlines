import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from job import Job
from job_sequencing_basic import JobSequencingBasic
from job_sequencing_optimized import JobSequencingOptimized
from real_world_examples import RealWorldExamples

class TestCases:
    """
    Comprehensive test cases for Job Sequencing algorithms.
    """
    
    @staticmethod
    def basic_test_case():
        """Basic test case for algorithm verification."""
        jobs = [
            Job("J1", 100, 2),
            Job("J2", 10, 1),
            Job("J3", 15, 2),
            Job("J4", 27, 1),
        ]
        print("📋 BASIC TEST CASE")
        print("Simple test case for algorithm verification")
        return jobs
    
    @staticmethod
    def standard_example():
        """Standard textbook example."""
        jobs = [
            Job("A", 20, 2),
            Job("B", 15, 2),
            Job("C", 10, 1),
            Job("D", 5, 3),
            Job("E", 1, 3),
        ]
        print("📚 STANDARD TEXTBOOK EXAMPLE")
        print("Classic job sequencing problem from algorithms textbook")
        return jobs
    
    @staticmethod
    def edge_case_same_deadlines():
        """Edge case: All jobs have same deadline."""
        jobs = [
            Job("S1", 50, 2),
            Job("S2", 40, 2),
            Job("S3", 30, 2),
            Job("S4", 20, 2),
            Job("S5", 10, 2),
        ]
        print("⚠️ EDGE CASE: SAME DEADLINES")
        print("All jobs have the same deadline - tests profit-based prioritization")
        return jobs
    
    @staticmethod
    def edge_case_tight_deadlines():
        """Edge case: Very tight deadlines."""
        jobs = [
            Job("T1", 100, 1),
            Job("T2", 90, 1),
            Job("T3", 80, 1),
            Job("T4", 70, 2),
            Job("T5", 60, 2),
        ]
        print("⏰ EDGE CASE: TIGHT DEADLINES")
        print("Multiple jobs competing for very few time slots")
        return jobs
    
    @staticmethod
    def large_scale_test():
        """Large scale test with many jobs."""
        jobs = []
        profits = [500, 400, 350, 300, 280, 250, 220, 200, 180, 150, 
                  140, 130, 120, 110, 100, 90, 80, 70, 60, 50]
        deadlines = [5, 3, 4, 2, 6, 3, 4, 2, 5, 3, 
                    4, 2, 5, 3, 4, 6, 2, 5, 3, 4]
        
        for i in range(20):
            jobs.append(Job(f"L{i+1:02d}", profits[i], deadlines[i]))
        
        print("📊 LARGE SCALE TEST")
        print("Testing algorithm performance with 20 jobs")
        return jobs
    
    @staticmethod
    def run_all_tests():
        """Run all test cases and compare algorithms."""
        test_cases = {
            "Basic Test": TestCases.basic_test_case(),
            "Standard Example": TestCases.standard_example(),
            "Same Deadlines": TestCases.edge_case_same_deadlines(),
            "Tight Deadlines": TestCases.edge_case_tight_deadlines(),
            "Large Scale": TestCases.large_scale_test()
        }
        
        # Add real-world scenarios
        test_cases.update(RealWorldExamples.get_all_scenarios())
        
        basic_scheduler = JobSequencingBasic()
        optimized_scheduler = JobSequencingOptimized()
        
        print("🧪 COMPREHENSIVE TEST SUITE")
        print("=" * 80)
        
        for test_name, jobs in test_cases.items():
            print(f"\n{'='*20} {test_name.upper()} {'='*20}")
            print()
            
            # Run basic algorithm
            basic_jobs, basic_profit, _ = basic_scheduler.schedule_jobs(jobs)
            
            # Run optimized algorithm
            opt_jobs, opt_profit, _ = optimized_scheduler.schedule_jobs(jobs)
            
            # Compare results
            print(f"📈 RESULTS COMPARISON:")
            print(f"   Basic Algorithm (O(n²)):     ${basic_profit:,} profit, {len(basic_jobs)} jobs")
            print(f"   Optimized Algorithm (O(n log n)): ${opt_profit:,} profit, {len(opt_jobs)} jobs")
            
            if basic_profit == opt_profit:
                print("   ✅ Both algorithms produced identical results")
            else:
                print("   ❌ Results differ - needs investigation")
            
            print("-" * 60)
        
        return test_cases

if __name__ == "__main__":
    TestCases.run_all_tests()

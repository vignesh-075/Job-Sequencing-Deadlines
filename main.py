#!/usr/bin/env python3
"""
Job Sequencing with Deadlines for Profit Optimization
Main execution file demonstrating both basic and optimized algorithms
with real-world scenarios from Amazon/Flipkart flash sales.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'tests'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'analysis'))

from job_sequencing_basic import JobSequencingBasic
from job_sequencing_optimized import JobSequencingOptimized
from real_world_examples import RealWorldExamples
from test_cases import TestCases
from performance_analysis import run_full_analysis
from visualization import JobSchedulingVisualizer, save_all_visualizations

def main():
    """Main function to demonstrate the Job Sequencing algorithms."""
    
    print("🚀 JOB SEQUENCING WITH DEADLINES FOR PROFIT OPTIMIZATION")
    print("=" * 80)
    print("Greedy Algorithm Implementation with Real-World Applications")
    print("Amazon & Flipkart Flash Sales | Cloud Computing | Manufacturing")
    print("=" * 80)
    
    # Initialize schedulers
    basic_scheduler = JobSequencingBasic()
    optimized_scheduler = JobSequencingOptimized()
    visualizer = JobSchedulingVisualizer()
    
    while True:
        print("\n📋 MENU OPTIONS:")
        print("1. 🛒 Amazon Flash Sale Demo")
        print("2. 🎉 Flipkart Big Billion Days Demo")
        print("3. ☁️  AWS Lambda Scheduling Demo")
        print("4. 🏭 Manufacturing Plant Demo")
        print("5. 🚚 Delivery Service Demo")
        print("6. 🧪 Run All Test Cases")
        print("7. ⚡ Performance Analysis")
        print("8. 📊 Create Visualizations")
        print("9. 📚 Algorithm Explanation")
        print("0. ❌ Exit")
        
        choice = input("\nEnter your choice (0-9): ").strip()
        
        if choice == "0":
            print("\n👋 Thank you for using Job Sequencing Optimizer!")
            break
        
        elif choice == "1":
            demo_scenario("Amazon Flash Sale", RealWorldExamples.amazon_flash_sale(), 
                         basic_scheduler, optimized_scheduler, visualizer)
        
        elif choice == "2":
            demo_scenario("Flipkart Big Billion Days", RealWorldExamples.flipkart_big_billion_days(), 
                         basic_scheduler, optimized_scheduler, visualizer)
        
        elif choice == "3":
            demo_scenario("AWS Lambda Scheduling", RealWorldExamples.aws_lambda_scheduling(), 
                         basic_scheduler, optimized_scheduler, visualizer)
        
        elif choice == "4":
            demo_scenario("Manufacturing Plant", RealWorldExamples.manufacturing_plant(), 
                         basic_scheduler, optimized_scheduler, visualizer)
        
        elif choice == "5":
            demo_scenario("Delivery Service", RealWorldExamples.delivery_service_optimization(), 
                         basic_scheduler, optimized_scheduler, visualizer)
        
        elif choice == "6":
            print("\n🧪 RUNNING COMPREHENSIVE TEST SUITE...")
            TestCases.run_all_tests()
        
        elif choice == "7":
            print("\n⚡ RUNNING PERFORMANCE ANALYSIS...")
            run_full_analysis()
        
        elif choice == "8":
            create_visualizations_menu(visualizer)
        
        elif choice == "9":
            show_algorithm_explanation()
        
        else:
            print("❌ Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")

def demo_scenario(name, jobs, basic_scheduler, optimized_scheduler, visualizer):
    """Demonstrate a specific scenario with both algorithms."""
    print(f"\n{'='*20} {name.upper()} {'='*20}")
    
    # Show job details
    print(f"\n📋 JOB DETAILS ({len(jobs)} jobs):")
    print("-" * 50)
    for job in jobs:
        print(f"  {job}")
    
    print(f"\n🔄 RUNNING ALGORITHMS...")
    
    # Run basic algorithm
    print(f"\n1️⃣ BASIC ALGORITHM (O(n²)):")
    basic_scheduler.print_schedule(jobs)
    
    # Run optimized algorithm
    print(f"\n2️⃣ OPTIMIZED ALGORITHM (O(n log n)):")
    optimized_scheduler.print_schedule(jobs)
    
    # Show detailed comparison
    visualizer.print_detailed_schedule_table(jobs, "Optimized")

def create_visualizations_menu(visualizer):
    """Menu for creating visualizations."""
    print("\n📊 VISUALIZATION OPTIONS:")
    print("1. Amazon Flash Sale Visualization")
    print("2. Flipkart Big Billion Days Visualization")
    print("3. Manufacturing Plant Visualization")
    print("4. All Scenarios Visualization")
    
    viz_choice = input("Enter choice (1-4): ").strip()
    
    scenarios = {
        "1": ("Amazon Flash Sale", RealWorldExamples.amazon_flash_sale()),
        "2": ("Flipkart Big Billion Days", RealWorldExamples.flipkart_big_billion_days()),
        "3": ("Manufacturing Plant", RealWorldExamples.manufacturing_plant())
    }
    
    if viz_choice in scenarios:
        name, jobs = scenarios[viz_choice]
        print(f"\n📊 Creating visualizations for {name}...")
        save_all_visualizations(jobs, name.replace(" ", "_"))
        visualizer.print_detailed_schedule_table(jobs)
    
    elif viz_choice == "4":
        print("\n📊 Creating visualizations for all scenarios...")
        for name, jobs in RealWorldExamples.get_all_scenarios().items():
            save_all_visualizations(jobs, name.replace(" ", "_"))
        print("✅ All visualizations created!")
    
    else:
        print("❌ Invalid choice.")

def show_algorithm_explanation():
    """Show detailed algorithm explanation."""
    print("\n🧠 ALGORITHM EXPLANATION")
    print("=" * 60)
    print("PROBLEM STATEMENT:")
    print("Given n jobs with profits and deadlines, schedule jobs to maximize")
    print("total profit while ensuring no job exceeds its deadline.")
    print()
    print("GREEDY STRATEGY:")
    print("1. Sort jobs by profit in descending order")
    print("2. For each job, find the latest available time slot ≤ deadline")
    print("3. Schedule the job if a slot is available")
    print()
    print("BASIC ALGORITHM (O(n²)):")
    print("• Uses array to track time slots")
    print("• Linear search for available slots")
    print("• Simple but inefficient for large inputs")
    print()
    print("OPTIMIZED ALGORITHM (O(n log n)):")
    print("• Uses Union-Find data structure")
    print("• Efficient slot finding with path compression")
    print("• Optimal for large-scale applications")
    print()
    print("REAL-WORLD APPLICATIONS:")
    print("• E-commerce: Prioritize high-value orders")
    print("• Cloud Computing: Allocate compute resources")
    print("• Manufacturing: Schedule high-margin products")
    print("• Logistics: Optimize delivery schedules")
    print("=" * 60)

if __name__ == "__main__":
    main()

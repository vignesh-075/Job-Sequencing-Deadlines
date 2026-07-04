from job import Job
import heapq

class JobSequencingOptimized:
    """
    Optimized implementation of Job Sequencing with Deadlines using Greedy Algorithm.
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    Uses Union-Find (Disjoint Set) data structure for efficient slot finding.
    """
    
    def __init__(self):
        self.scheduled_jobs = []
        self.total_profit = 0
        self.parent = {}
    
    def find_parent(self, x):
        """Find parent with path compression for Union-Find."""
        if self.parent[x] != x:
            self.parent[x] = self.find_parent(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        """Union operation for Union-Find."""
        px, py = self.find_parent(x), self.find_parent(y)
        if px != py:
            self.parent[px] = py
    
    def schedule_jobs(self, jobs):
        """
        Schedule jobs to maximize profit using optimized greedy approach.
        
        Args:
            jobs: List of Job objects
            
        Returns:
            tuple: (scheduled_jobs, total_profit, schedule_sequence)
        """
        if not jobs:
            return [], 0, []
        
        # Step 1: Sort jobs by profit in descending order - O(n log n)
        sorted_jobs = sorted(jobs, key=lambda x: x.profit, reverse=True)
        
        # Step 2: Find maximum deadline
        max_deadline = max(job.deadline for job in jobs)
        
        # Step 3: Initialize Union-Find structure
        # parent[i] points to the next available slot <= i
        self.parent = {i: i for i in range(max_deadline + 1)}
        
        self.scheduled_jobs = []
        self.total_profit = 0
        job_slots = {}  # To track which job is in which slot
        
        # Step 4: Schedule each job - O(n log n) with Union-Find
        for job in sorted_jobs:
            # Find the latest available slot before or at deadline
            available_slot = self.find_parent(min(job.deadline, max_deadline))
            
            if available_slot > 0:  # Slot is available
                self.scheduled_jobs.append(job)
                self.total_profit += job.profit
                job_slots[available_slot] = job
                
                # Union current slot with previous slot
                # This makes parent[available_slot] point to available_slot-1
                self.union(available_slot, available_slot - 1)
        
        # Create schedule sequence for visualization
        schedule_sequence = []
        for slot in sorted(job_slots.keys()):
            schedule_sequence.append((slot, job_slots[slot]))
        
        return self.scheduled_jobs, self.total_profit, schedule_sequence
    
    def print_schedule(self, jobs):
        """Print the job schedule in a formatted way."""
        scheduled_jobs, total_profit, schedule_sequence = self.schedule_jobs(jobs)
        
        print("=" * 60)
        print("JOB SEQUENCING WITH DEADLINES - OPTIMIZED ALGORITHM")
        print("=" * 60)
        print(f"Algorithm: Greedy + Union-Find (O(n log n) complexity)")
        print(f"Total Jobs: {len(jobs)}")
        print(f"Scheduled Jobs: {len(scheduled_jobs)}")
        print(f"Total Profit: ${total_profit:,}")
        print()
        
        if schedule_sequence:
            print("SCHEDULE SEQUENCE:")
            print("-" * 40)
            print(f"{'Time Slot':<10} {'Job ID':<10} {'Profit':<10} {'Deadline':<10}")
            print("-" * 40)
            for slot, job in schedule_sequence:
                print(f"{slot:<10} {job.job_id:<10} ${job.profit:<9} {job.deadline:<10}")
        
        print()
        print("SCHEDULED JOBS DETAILS:")
        print("-" * 50)
        for job in scheduled_jobs:
            print(f"  {job}")
        
        # Show unscheduled jobs
        unscheduled = [job for job in jobs if job not in scheduled_jobs]
        if unscheduled:
            print()
            print("UNSCHEDULED JOBS:")
            print("-" * 30)
            for job in unscheduled:
                print(f"  {job} (Missed deadline)")
        
        print("=" * 60)
        return scheduled_jobs, total_profit

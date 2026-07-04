from job import Job

class JobSequencingBasic:
    """
    Basic implementation of Job Sequencing with Deadlines using Greedy Algorithm.
    Time Complexity: O(n²)
    Space Complexity: O(n)
    """
    
    def __init__(self):
        self.scheduled_jobs = []
        self.total_profit = 0
        self.time_slots = []
    
    def schedule_jobs(self, jobs):
        """
        Schedule jobs to maximize profit using greedy approach.
        
        Args:
            jobs: List of Job objects
            
        Returns:
            tuple: (scheduled_jobs, total_profit, schedule_sequence)
        """
        if not jobs:
            return [], 0, []
        
        # Step 1: Sort jobs by profit in descending order
        sorted_jobs = sorted(jobs, key=lambda x: x.profit, reverse=True)
        
        # Step 2: Find maximum deadline to determine time slots
        max_deadline = max(job.deadline for job in jobs)
        
        # Step 3: Initialize time slots (1-indexed, 0 means free)
        self.time_slots = [0] * (max_deadline + 1)
        self.scheduled_jobs = []
        self.total_profit = 0
        
        # Step 4: Schedule each job in the latest available slot before its deadline
        for job in sorted_jobs:
            # Find the latest available slot before or at the deadline
            for slot in range(min(job.deadline, max_deadline), 0, -1):
                if self.time_slots[slot] == 0:  # Slot is free
                    self.time_slots[slot] = job.job_id
                    self.scheduled_jobs.append(job)
                    self.total_profit += job.profit
                    break
        
        # Create schedule sequence for visualization
        schedule_sequence = []
        for i in range(1, len(self.time_slots)):
            if self.time_slots[i] != 0:
                job_id = self.time_slots[i]
                job = next(j for j in jobs if j.job_id == job_id)
                schedule_sequence.append((i, job))
        
        return self.scheduled_jobs, self.total_profit, schedule_sequence
    
    def print_schedule(self, jobs):
        """Print the job schedule in a formatted way."""
        scheduled_jobs, total_profit, schedule_sequence = self.schedule_jobs(jobs)
        
        print("=" * 60)
        print("JOB SEQUENCING WITH DEADLINES - BASIC ALGORITHM")
        print("=" * 60)
        print(f"Algorithm: Greedy Approach (O(n²) complexity)")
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

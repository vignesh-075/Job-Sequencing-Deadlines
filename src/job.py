class Job:
    """
    Represents a job with an ID, profit, and deadline.
    """
    def __init__(self, job_id, profit, deadline):
        self.job_id = job_id
        self.profit = profit
        self.deadline = deadline
    
    def __str__(self):
        return f"Job({self.job_id}, Profit: {self.profit}, Deadline: {self.deadline})"
    
    def __repr__(self):
        return self.__str__()
    
    def __lt__(self, other):
        # For sorting by profit in descending order
        return self.profit > other.profit

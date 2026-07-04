import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from job import Job

class RealWorldExamples:
    """
    Real-world test cases for Job Sequencing with Deadlines.
    Based on Amazon/Flipkart flash sales, cloud computing, and manufacturing scenarios.
    """
    
    @staticmethod
    def amazon_flash_sale():
        """
        Amazon Flash Sale Scenario:
        High-value orders need to be processed before delivery capacity runs out.
        Each order has a profit margin and delivery deadline.
        """
        jobs = [
            Job("ORD001", 5000, 4),  # Premium Electronics - High profit, flexible deadline
            Job("ORD002", 1200, 2),  # Fashion Item - Medium profit, tight deadline
            Job("ORD003", 3500, 3),  # Home Appliance - High profit, medium deadline
            Job("ORD004", 800, 1),   # Book Set - Low profit, immediate deadline
            Job("ORD005", 2800, 3),  # Sports Equipment - Medium profit, medium deadline
            Job("ORD006", 4200, 5),  # Furniture - High profit, flexible deadline
            Job("ORD007", 1500, 2),  # Beauty Products - Medium profit, tight deadline
            Job("ORD008", 6000, 4),  # Laptop - Highest profit, flexible deadline
        ]
        
        print("🛒 AMAZON FLASH SALE SCENARIO")
        print("Processing high-value orders before delivery capacity runs out")
        print("Jobs represent orders with profit margins and delivery deadlines")
        return jobs
    
    @staticmethod
    def flipkart_big_billion_days():
        """
        Flipkart Big Billion Days Scenario:
        Prioritizing high-margin product fulfillment during peak sale period.
        """
        jobs = [
            Job("FLK001", 7500, 3),  # Smartphone - Premium profit
            Job("FLK002", 2200, 2),  # Clothing - Medium profit
            Job("FLK003", 4800, 4),  # TV - High profit
            Job("FLK004", 1100, 1),  # Accessories - Low profit
            Job("FLK005", 3300, 2),  # Kitchen Appliance - Medium-high profit
            Job("FLK006", 5500, 5),  # Gaming Console - High profit
            Job("FLK007", 1800, 3),  # Books - Low-medium profit
            Job("FLK008", 6200, 4),  # Tablet - High profit
            Job("FLK009", 2900, 2),  # Shoes - Medium profit
            Job("FLK010", 4100, 3),  # Headphones - Medium-high profit
        ]
        
        print("🎉 FLIPKART BIG BILLION DAYS SCENARIO")
        print("Prioritizing high-margin product fulfillment during peak sale")
        print("Jobs represent product orders with profit margins and shipping deadlines")
        return jobs
    
    @staticmethod
    def aws_lambda_scheduling():
        """
        AWS Lambda Function Scheduling:
        Allocating limited compute slots to most profitable tasks before timeout.
        """
        jobs = [
            Job("LAMBDA001", 450, 2),   # Data Processing - High compute profit
            Job("LAMBDA002", 200, 1),   # Simple API Call - Low profit
            Job("LAMBDA003", 380, 3),   # Image Processing - Medium-high profit
            Job("LAMBDA004", 150, 1),   # Log Processing - Low profit
            Job("LAMBDA005", 520, 4),   # ML Inference - Highest profit
            Job("LAMBDA006", 320, 2),   # Database Query - Medium profit
            Job("LAMBDA007", 280, 2),   # File Conversion - Medium profit
            Job("LAMBDA008", 410, 3),   # Video Processing - High profit
        ]
        
        print("☁️ AWS LAMBDA SCHEDULING SCENARIO")
        print("Allocating limited compute slots to most profitable tasks")
        print("Jobs represent Lambda functions with execution costs and timeouts")
        return jobs
    
    @staticmethod
    def manufacturing_plant():
        """
        Manufacturing Plant Scenario:
        Scheduling production jobs for high-margin products before shipment deadlines.
        """
        jobs = [
            Job("MFG001", 12000, 5),  # Luxury Car Parts - Highest profit
            Job("MFG002", 3500, 2),   # Electronics Components - Medium profit
            Job("MFG003", 8500, 4),   # Industrial Equipment - High profit
            Job("MFG004", 2200, 2),   # Consumer Goods - Low-medium profit
            Job("MFG005", 6800, 3),   # Medical Devices - High profit
            Job("MFG006", 1800, 1),   # Packaging Materials - Low profit
            Job("MFG007", 9200, 4),   # Aerospace Components - Very high profit
            Job("MFG008", 4100, 3),   # Automotive Parts - Medium-high profit
            Job("MFG009", 2800, 2),   # Textiles - Medium profit
            Job("MFG010", 5500, 3),   # Chemical Products - High profit
        ]
        
        print("🏭 MANUFACTURING PLANT SCENARIO")
        print("Scheduling production jobs for high-margin products")
        print("Jobs represent production orders with profit margins and shipment deadlines")
        return jobs
    
    @staticmethod
    def delivery_service_optimization():
        """
        Delivery Service Optimization:
        Prioritizing high-value deliveries within time windows.
        """
        jobs = [
            Job("DEL001", 850, 3),   # Premium Delivery - High profit
            Job("DEL002", 320, 1),   # Standard Delivery - Low profit
            Job("DEL003", 650, 2),   # Express Delivery - Medium-high profit
            Job("DEL004", 180, 1),   # Economy Delivery - Very low profit
            Job("DEL005", 920, 4),   # Same-day Premium - Highest profit
            Job("DEL006", 420, 2),   # Next-day Delivery - Medium profit
            Job("DEL007", 750, 3),   # Priority Delivery - High profit
            Job("DEL008", 280, 1),   # Regular Delivery - Low profit
            Job("DEL009", 580, 2),   # Fast Delivery - Medium profit
            Job("DEL010", 1100, 4),  # VIP Delivery - Very high profit
        ]
        
        print("🚚 DELIVERY SERVICE OPTIMIZATION SCENARIO")
        print("Prioritizing high-value deliveries within time windows")
        print("Jobs represent delivery orders with profit margins and time constraints")
        return jobs
    
    @staticmethod
    def get_all_scenarios():
        """Get all real-world scenarios for comprehensive testing."""
        return {
            "Amazon Flash Sale": RealWorldExamples.amazon_flash_sale(),
            "Flipkart Big Billion Days": RealWorldExamples.flipkart_big_billion_days(),
            "AWS Lambda Scheduling": RealWorldExamples.aws_lambda_scheduling(),
            "Manufacturing Plant": RealWorldExamples.manufacturing_plant(),
            "Delivery Service": RealWorldExamples.delivery_service_optimization()
        }

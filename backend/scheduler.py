"""
Scheduler Module
Handles periodic health checks using APScheduler
"""
import json
import asyncio
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from monitor import HealthMonitor


class HealthCheckScheduler:
    """Manages scheduled health checks"""
    
    def __init__(self, config_path: str = "backend/config.json"):
        self.config_path = config_path
        self.monitor = HealthMonitor()
        self.scheduler = AsyncIOScheduler()
        self.config = self._load_config()
    
    def _load_config(self) -> dict:
        """Load configuration from JSON file"""
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Config file not found: {self.config_path}")
            return {"apis": [], "check_interval_seconds": 30}
    
    async def check_all_apis(self):
        """Check health of all configured APIs"""
        tasks = []
        for api in self.config.get("apis", []):
            task = self.monitor.check_api_health(
                name=api["name"],
                url=api["url"],
                method=api.get("method", "GET"),
                timeout=api.get("timeout", 5)
            )
            tasks.append(task)
        
        if tasks:
            await asyncio.gather(*tasks)
            print(f"Checked {len(tasks)} APIs at {asyncio.get_event_loop().time()}")
    
    def start(self):
        """Start the scheduler"""
        interval = self.config.get("check_interval_seconds", 30)
        
        # Add job to scheduler
        self.scheduler.add_job(
            self.check_all_apis,
            trigger=IntervalTrigger(seconds=interval),
            id='health_check',
            name='API Health Check',
            replace_existing=True
        )
        
        # Run initial check
        asyncio.create_task(self.check_all_apis())
        
        self.scheduler.start()
        print(f"Scheduler started. Checking APIs every {interval} seconds.")
    
    def stop(self):
        """Stop the scheduler"""
        self.scheduler.shutdown()
        print("Scheduler stopped.")

"""
API Health Monitor Module
Handles checking the health status of configured APIs
"""
import time
from datetime import datetime
from typing import Dict, List, Optional
import httpx
from pydantic import BaseModel


class APIStatus(BaseModel):
    """Model for API health status"""
    name: str
    url: str
    status: str  # "up", "down", "error"
    status_code: Optional[int] = None
    response_time_ms: Optional[float] = None
    last_checked: str
    error_message: Optional[str] = None


class HealthMonitor:
    """Monitors health of configured APIs"""
    
    def __init__(self):
        self.api_statuses: Dict[str, APIStatus] = {}
    
    async def check_api_health(self, name: str, url: str, method: str = "GET", timeout: int = 5) -> APIStatus:
        """
        Check the health of a single API endpoint
        
        Args:
            name: Friendly name for the API
            url: URL to check
            method: HTTP method (default: GET)
            timeout: Request timeout in seconds
            
        Returns:
            APIStatus object with health information
        """
        start_time = time.time()
        last_checked = datetime.now().isoformat()
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.request(
                    method=method,
                    url=url,
                    timeout=timeout
                )
                
                response_time = (time.time() - start_time) * 1000  # Convert to ms
                
                status = "up" if response.status_code < 400 else "down"
                
                api_status = APIStatus(
                    name=name,
                    url=url,
                    status=status,
                    status_code=response.status_code,
                    response_time_ms=round(response_time, 2),
                    last_checked=last_checked
                )
                
        except httpx.TimeoutException:
            api_status = APIStatus(
                name=name,
                url=url,
                status="down",
                last_checked=last_checked,
                error_message=f"Request timeout after {timeout}s"
            )
            
        except Exception as e:
            api_status = APIStatus(
                name=name,
                url=url,
                status="error",
                last_checked=last_checked,
                error_message=str(e)
            )
        
        # Store the status
        self.api_statuses[name] = api_status
        return api_status
    
    def get_all_statuses(self) -> List[APIStatus]:
        """Get all API statuses"""
        return list(self.api_statuses.values())
    
    def get_status(self, name: str) -> Optional[APIStatus]:
        """Get status for a specific API"""
        return self.api_statuses.get(name)

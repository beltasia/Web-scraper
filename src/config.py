"""Configuration management"""

import json
from pathlib import Path
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class Config:
    """Configuration manager"""
    
    DEFAULT_CONFIG = {
        'rate_limit': 1.0,
        'timeout': 10,
        'verify_robots': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'output_dir': 'output',
        'max_retries': 3,
        'retry_backoff': 1,
    }
    
    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize config
        
        Args:
            config_file: Path to config JSON file
        """
        self.config_file = Path(config_file) if config_file else Path("config/settings.json")
        self.config = self.DEFAULT_CONFIG.copy()
        
        # Load existing config if available
        if self.config_file.exists():
            self.load()
    
    def load(self):
        """Load config from file"""
        try:
            with open(self.config_file, 'r') as f:
                user_config = json.load(f)
                self.config.update(user_config)
            logger.info(f"Config loaded from {self.config_file}")
        except Exception as e:
            logger.error(f"Error loading config: {e}")
    
    def save(self):
        """Save config to file"""
        try:
            self.config_file.parent.mkdir(parents=True, exist_ok=True)
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            logger.info(f"Config saved to {self.config_file}")
        except Exception as e:
            logger.error(f"Error saving config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get config value"""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any):
        """Set config value"""
        self.config[key] = value
    
    def to_dict(self) -> Dict[str, Any]:
        """Get config as dictionary"""
        return self.config.copy()
    
    def reset_to_defaults(self):
        """Reset to default config"""
        self.config = self.DEFAULT_CONFIG.copy()
        logger.info("Config reset to defaults")


if __name__ == "__main__":
    # Example usage
    config = Config()
    print(f"Rate limit: {config.get('rate_limit')}")
    config.set('rate_limit', 2.0)
    config.save()

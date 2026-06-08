import logging
import sys

def setup_logger():
    """Configures logging to write to a file, keeping the console clean for CLI output."""
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # File Handler - Logs everything including DEBUG
    file_handler = logging.FileHandler("bot.log")
    file_handler.setLevel(logging.DEBUG)
    
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    
    # Avoid duplicate logs if called multiple times
    if not logger.handlers:
        logger.addHandler(file_handler)
        
    return logger

logger = setup_logger()
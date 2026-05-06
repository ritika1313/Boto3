# ------------------------------------------Scheduling ------------------------------------------------------------------
# Schedule is a python library used to run tasks automatically at specific intervals.
# Ex. Runs every 5 sec, runs every day, runs every hour
# It is mainly used for: 1. Automation 2. Monitoring  3. Backup jobs 4. Cleanup tasks

# These Modules are required
import schedule                     #Schedule tasks
import time                         #Add delay using sleep (pause/stop)
import logging                      #Display logs/message

# Sets logging level
logging.basicConfig(level=logging.INFO)
# Create Logger Object
log = logging.getLogger(__name__)

# Function 1 -> perform health checking, Monitoring
def health_check():
    log.info("Running health check..")

# Function 2 -> Deleting old logs, Cleaning log files
def cleanup_logs():
    log.info("Cleaning up all logs..")

# Function 3 -> Taking database backup
def backup_database():
    log.info("Starting DB backup....")
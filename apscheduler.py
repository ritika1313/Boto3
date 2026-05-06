#--------------------------------------------------AP Scheduling --------------------------------------------------------------
# APScheduler = Advanced Python Scheduler
# Used for: 1. Task Scheduling 2. Automation 3. Background jobs 4. Periodic execution
# This is more powerful than normal schedule library.
# BlockingScheduler -> it blocks the main thread and continously runs scheduled jobs. 
import apscheduler
from apscheduler.schedulers.blocking import BlockingScheduler
import logging

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

def health_check():
    log.info("Running health check..")

def backup_database():
    log.info("Starting DB backup..")

def cleanup_logs():
    log.info("Cleaning up old logs")

# Create scheduler object
scheduler = BlockingScheduler()

# Add jobs
scheduler.add_job(health_check, 'interval', seconds=5)   #run after every 5 sec
scheduler.add_job(backup_database, 'interval', seconds=10) # run after every 10 sec
scheduler.add_job(cleanup_logs, 'interval', seconds=15) # run after every 15 sec

# Start scheduler
scheduler.start()   # program keep running continously

# what is the diff between the imperative and declarative way ??
#  Imperative means => Tells how to do something step-by-step
# Declarative Programming => Tell what should happen
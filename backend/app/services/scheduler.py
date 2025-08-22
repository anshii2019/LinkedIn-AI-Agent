from apscheduler.schedulers.background import BackgroundScheduler
from .publisher import publish_post_job

scheduler = BackgroundScheduler()

def schedule_post(plan_id: str, when_dt):
    scheduler.add_job(publish_post_job, 'date', run_date=when_dt, args=[plan_id])

def start_scheduler():
    scheduler.start()

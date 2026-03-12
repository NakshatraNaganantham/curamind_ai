from celery import shared_task
import time

@shared_task
def process_medical_image(record_id):
    print("AI processing started for:", record_id)

    # simulate AI work
    time.sleep(5)

    print("AI processing finished")

    return "Completed"
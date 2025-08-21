"""
Celery tasks for the Commercial Terms application.
"""

import time
from celery import shared_task
from django.utils import timezone
from .models import ProcessingTask


@shared_task(bind=True)
def process_commercial_terms_task(self, task_id):
    """
    Background task to process commercial terms.
    Simulates processing by sleeping for 15 seconds.
    """
    try:
        # Get the processing task
        processing_task = ProcessingTask.objects.get(task_id=task_id)
        
        # Update status to processing
        processing_task.status = 'processing'
        processing_task.started_at = timezone.now()
        processing_task.save()
        
        # Simulate processing time (15 seconds)
        time.sleep(15)
        
        # Update status to completed
        processing_task.status = 'completed'
        processing_task.completed_at = timezone.now()
        processing_task.result = {
            'message': 'Commercial terms processed successfully',
            'processed_at': timezone.now().isoformat(),
            'commercial_term_id': processing_task.commercial_term.id
        }
        processing_task.save()
        
        return {
            'status': 'completed',
            'task_id': task_id,
            'result': processing_task.result
        }
        
    except ProcessingTask.DoesNotExist:
        return {
            'status': 'failed',
            'error': f'Processing task {task_id} not found'
        }
    except Exception as e:
        # Update status to failed
        try:
            processing_task = ProcessingTask.objects.get(task_id=task_id)
            processing_task.status = 'failed'
            processing_task.error_message = str(e)
            processing_task.completed_at = timezone.now()
            processing_task.save()
        except ProcessingTask.DoesNotExist:
            pass
        
        return {
            'status': 'failed',
            'error': str(e)
        }


@shared_task
def cleanup_old_tasks():
    """
    Clean up old completed tasks (older than 30 days).
    """
    from datetime import timedelta
    
    cutoff_date = timezone.now() - timedelta(days=30)
    deleted_count = ProcessingTask.objects.filter(
        status='completed',
        completed_at__lt=cutoff_date
    ).delete()[0]
    
    return f'Deleted {deleted_count} old completed tasks' 
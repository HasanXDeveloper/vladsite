"""Gunicorn configuration file"""
import multiprocessing

# Server socket
bind = 'unix:/home/django/itprog/gunicorn.sock'

# Worker processes
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = 'sync'
worker_connections = 1000
timeout = 30
keepalive = 2

# Logging
accesslog = '/home/django/itprog/logs/gunicorn-access.log'
errorlog = '/home/django/itprog/logs/gunicorn-error.log'
loglevel = 'info'

# Process naming
proc_name = 'itprog'

# Server mechanics
daemon = False
pidfile = '/home/django/itprog/gunicorn.pid'
user = 'django'
group = 'www-data'
tmp_upload_dir = None

# Security
limit_request_line = 4094
limit_request_fields = 100
limit_request_field_size = 8190

import os
from logging.config import dictConfig

def setup_logging():
  os.makedirs("logs", exist_ok=True)
  dictConfig({
    'version': 1,
    'formatters': {
      'default': {
          'format': '[%(asctime)s] [%(levelname)s] [%(name)s:%(lineno)d] %(message)s',
      },
    },
    'handlers': {
      'console': {
        'class': 'logging.StreamHandler',
        'formatter': 'default',
      },
      'file': {
        'class': 'logging.FileHandler',
        'filename': 'logs/app.log',
        'formatter': 'default',
        'mode': 'a',
      },
    },
    'root': {
      'level': 'DEBUG',
      'handlers': ['console', 'file'],
    },
})
import logging
import os
import yaml


CONFIGFILE = os.environ.get('LOGGING_CONFIG_FILE')


def get_logger(name=__name__, filepath=CONFIGFILE):
    if filepath:
        with open(filepath, 'r') as f:
            logconfig = yaml.safe_load(f.read())
        logging.config.dictConfig(logconfig)
    return logging.getLogger(name=name)

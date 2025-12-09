from flasktemplate.logging import get_logger


def test_logging_default_name():
    logger = get_logger()
    assert logger.name == 'flasktemplate.logging'


def test_logging_set_a_name():
    logger = get_logger('my.logger')
    assert logger.name == 'my.logger'


def test_logging_dunder_name():
    logger = get_logger(name=__name__)
    assert logger.name == 'tests.flasktemplate.test_logging'

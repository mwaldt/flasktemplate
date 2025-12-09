import os

from flask import Flask


def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    # config loading
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('FLASK_SECRET', 'dev'),

    )

    # a simple health check positive route
    @app.route('/health/ok')
    def ok_resp():
        return {"status": "ok"}

    # a simple health check negative route
    @app.route('/health/boom')
    def error_resp():
        raise Exception("boom!")

    return app

# flask template repo

This is a quick template repo for a basic flask application.


## Setup

After making a copy of this repo:
1. setup environment `cp .env-example .env`
    - replace the flask secret: `python -c "import uuid; print(uuid.uuid4())"`
    - add or remove any entries you may need to for your project
1. rename the template
    - `find . \( ! -regex '.*/\..*' \) -type f | xargs sed -i 's/flasttemplate\$NEWNAME/g'`
    - `mv flasktemplate $NEWNAME`
    - `mv tests/flasktemplate tests/$YOURNAME`

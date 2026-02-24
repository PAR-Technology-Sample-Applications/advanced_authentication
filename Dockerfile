# Dockerfile
# Copyright © 2026, PAR Technology Incorporated
# This application is distributable under the terms of O'Saasy License.
# See LICENSE.txt at the top of the repository or the license template at
# http://www.osaasy.dev

FROM python:3.15-rc-slim-trixie
RUN apt update &&  apt install sqlite3 && pip install requests && pip install pytimedinput
COPY . /app
CMD ["python", "/app/python/cli.py"]
#CMD ["/bin/bash"]

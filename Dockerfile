FROM python:3.12
RUN apt update &&  apt install sqlite3 && pip install requests && pip install pytimedinput
COPY . /app
#CMD ["python", "/app/python/x_pch_digest_generator.py"]
CMD ["/bin/bash"]

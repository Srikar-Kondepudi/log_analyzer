FROM python:3.11-slim



WORKDIR /workspace



RUN mkdir -p /workspace/data



COPY data/system.log /workspace/data/system.log

COPY solution.sh /workspace/solution.sh

COPY run-tests.sh /workspace/run-tests.sh

COPY tests/ /workspace/tests/



RUN apt-get update && apt-get install -y bash



CMD ["/bin/bash"]


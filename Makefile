build:
	esphome compile ta.yaml

run:
	esphome run ta.yaml

init-dev:
	python3 -m venv .venv
	source .venv/bin/activate && \
	    pip install --upgrade pip && \
	    pip install esphome

update-dev:
	source .venv/bin/activate && \
	    pip install --upgrade pip && \
	    pip install --upgrade esphome

SHELL:= /usr/bin/zsh
VENV_DIR = .venv

setup:
	python3 -m venv ${VENV_DIR}
	${VENV_DIR}/bin/activate
	pip3 install -r requirements.txt
activate:
	source ${VENV_DIR}/bin/activate
clean:
	rm -rf ${VENV_DIR}


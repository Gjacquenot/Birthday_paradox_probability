all: build builddoc

build:
	docker build . -t oo

buildhtml:
	cd doc && \
	docker run -v $(shell pwd)/doc:/zz -w /zz --entrypoint /bin/bash --rm oo -c \
		"sphinx-build -M html source build"

builddoc:
	cd doc && \
	docker run -v $(shell pwd)/doc:/zz -w /zz --entrypoint /bin/bash --rm oo -c \
		"sphinx-build -M latexpdf source build && cd build/latex && make"
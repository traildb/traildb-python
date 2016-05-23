.PHONY: test

test:
	PYTHONPATH="$$PYTHONPATH:." python test/test.py
	PYTHONPATH="$$PYTHONPATH:." python test/test_filter.py

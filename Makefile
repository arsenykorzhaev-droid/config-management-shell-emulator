.PHONY: test clean

test:
	python src/main.py --input tests/test_program.yaml --output out.bin --test

clean:
	rm -f out.bin
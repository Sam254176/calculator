#Calculator
a python 3 calculator used from the terminal, built step by step in SCCM4910

## what it will do
you can add subtract multiply and divide numbers and display the result
this will also be able to run batch calculations automatically when given a document containing data

## how to run it
Run: python3 calculator.py
enter the first number, operator (+ - * /), then second number
the program prints result: followed by the answer
./run.sh use test 6*7 should give 42 then use ctrl c to exit
use source /opt/python-venv/sccm-4910/bin/activate to enter the sccm4910 environment
use ./check.sh to run the tests which should all pass

Run: pyhton3 batch_runner.py normal.csv results.txt 
this will run the batch calculator python file using the data from the input (normal.csv) and output the results into the output file (results.txt)
./check.sh can be used again to test the batch calculator python file with all tests passing

run: podman load -i ~/Downloads/calculator-image.tar
to load the podman image from the github repository
run: podman run --rm sccm4910-cdf2fb6312f8:<current vertion number>
this runs the podman image and the smoke check

## setting up the .git
open hooks in the .git folder then find the pre commit hook
inside write
#!/bin/bash                                                                     

cd <input where your version is stored>
bash check.sh


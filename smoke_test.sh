#!/bin/bash

set -e

if [ ! -f results.txt ]; then
	echo "ERROR: CSV file doesnt exist"
	exit 1
fi
expected_result="6,OK,-3.0,"
actual_result=$(tail -n 1 results.txt | tr -d '\r')
if [ "$actual_result" != "$expected_result" ]; then
	echo "ERROR: the actual result doesnt match the expected result"
	exit 1
fi
echo "smoke test successful" 

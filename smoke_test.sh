#!/bin/bash

set -e

if [! -f results.csv]; then
	echo "ERROR: CSV file doesnt exist"
	exit 1
fi
expected_result = "6,OK,-3.0,"
actual_result = $(tail -n l results.txt | tr -d '\r')
if["$actual_result" != "$expected_result"]; then
	echo "ERROR: the actual result doesnt match the expected resul"
	exit 1
fi
 

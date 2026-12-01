#!/bin/bash

jour_max="$1"

for ((jour=1; jour<=jour_max; jour++ ))
do
    echo "Jour $jour"
    mkdir "Jour$jour"
    touch "Jour$jour/Jour$jour.1.py"
    touch "Jour$jour/Jour$jour.2.py"
    touch "Jour$jour/Jour$jour.test.txt"
    touch "Jour$jour/Jour$jour.txt"
done
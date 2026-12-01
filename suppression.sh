#!/bin/bash

jour_max="$1"

for ((jour=1; jour<=jour_max; jour++ ))
do
    rm -r "Jour$jour"
done
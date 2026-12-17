#/!bin/bash

counter=0

while [ "$counter" -le 10 ];
do
	pytest -v -k test_get_random_recipe_endpoint
	((counter++))
done

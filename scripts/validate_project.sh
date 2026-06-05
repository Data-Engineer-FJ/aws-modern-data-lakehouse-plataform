#!/bin/bash

echo "Validating project structure..."

folders=(
".github"
"datasets"
"glue_jobs"
"data_quality"
"athena"
"terraform"
"tests"
"scripts"
"docs"
)

for folder in "${folders[@]}"
do
if [ -d "$folder" ]; then
echo "OK: $folder"
else
echo "ERROR: Missing $folder"
fi
done

echo "Validation completed."

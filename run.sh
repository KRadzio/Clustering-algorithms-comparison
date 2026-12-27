search_dir=./WindFarmB/datasets
for entry in "$search_dir"/*
do
    echo "Processing $entry"
    /home/rat/studia/Sus/Care_To_Compare/.venv/bin/python /home/rat/studia/Sus/Care_To_Compare/projekt.py "$entry" -s
done
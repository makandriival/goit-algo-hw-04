# Завдання 1:
# python3 main.py ./source ./dest - run to test

import argparse
import os
import shutil

def main():
    parser = argparse.ArgumentParser(description='Copy files from source to dest')
    parser.add_argument('source')
    parser.add_argument('destination')
    
    args = parser.parse_args()
    
    source_dir = os.path.realpath(args.source)
    destination_dir = os.path.realpath(args.destination)
    
    if not os.path.exists(destination_dir):
        os.makedirs(destination_dir)

    copy_files(source_dir, destination_dir)

def copy_files(source, destination):
    try:
        for item in os.listdir(source):
            source_item = os.path.realpath(os.path.join(source, item))

            if os.path.isdir(source_item):
                copy_files(source_item, destination, )
            elif os.path.isfile(source_item):
                file_extension = os.path.splitext(item)[1][1:]
                if not file_extension:
                    file_extension = 'no_extension'
                target_dir = os.path.join(destination, file_extension)
                
                if not os.path.exists(target_dir):
                    os.makedirs(target_dir)
                
                shutil.copy2(source_item, target_dir)
    except Exception as e:
        print(f"Error processing {source}: {e}")

if __name__ == "__main__":
    main()


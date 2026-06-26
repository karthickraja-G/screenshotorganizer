import os
import re
import shutil
import zipfile


def extract_number(filepath):
    filename = os.path.basename(filepath)

    match = re.search(r"Screenshot\s*\((\d+)\)", filename)

    if match:
        return int(match.group(1))

    return float("inf")


def organize_images(selected_files, output_folder, counts):

    selected_files.sort(key=extract_number)

    total = sum(counts.values())

    if total != len(selected_files):
        raise Exception(
            f"Selected {len(selected_files)} images but entered {total}."
        )

    index = 0

    for day, count in counts.items():

        day_folder = os.path.join(output_folder, day)

        os.makedirs(day_folder, exist_ok=True)

        for _ in range(count):

            src = selected_files[index]

            filename = os.path.basename(src)

            dst = os.path.join(day_folder, filename)

            shutil.copy2(src, dst)

            index += 1


def create_zip(folder):

    zip_name = folder + ".zip"

    with zipfile.ZipFile(zip_name, "w", zipfile.ZIP_DEFLATED) as zipf:

        for root, dirs, files in os.walk(folder):

            for file in files:

                full = os.path.join(root, file)

                arc = os.path.relpath(full, folder)

                zipf.write(full, arc)

    return zip_name
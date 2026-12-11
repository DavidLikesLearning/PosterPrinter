PosterPrinter
A little tool to make a (hopefully) high resolution image into a printable PDF for a do-it-yourself poster. Currently on Python with US Letter paper. Nonetheless, we acknowledge the superiority of the ISO 216 A paper sizes, which are cooler.

Environment setup

Install Python 3 if needed, then open a terminal in the PosterPrinter folder.
Create and activate a virtual environment to keep the project's libraries together.

macOS / Linux:

python3 -m venv .venv
source .venv/bin/activate

Windows (PowerShell):

py -m venv .venv
.\.venv\Scripts\Activate.ps1

With the environment active, install the required libraries:

python -m pip install -r requirements.txt

requirements.txt installs Pillow, the image-processing library used by the script.
The other script imports are part of Python's standard library.

Run the tool from the same terminal:

python poster_printer.py image.png
python poster_printer.py image.png --dpi 300 --output-folder output/poster

When finished, leave the environment with:

deactivate

DPI defaults to 300. You can change this with `--dpi` argument from the terminal. Lower dpi will make larger posters. The output folder defaults to the current directory and is
created automatically if needed. The PDF uses the input filename (e.g.,
image.pdf); an existing PDF with that name is replaced. JPEG and other
Pillow-supported image formats also work. Transparent areas use the same
near-white background as the page padding.

The script preserves the notebook's landscape layout and page order (top to
bottom within each column, then left to right). Like the notebook, it uses
10.25 × 7.75 inch tiles plus 0.5 inch padding on every edge, producing
11.25 × 8.75 inch PDF pages. Select your printer's fit-to-page option for US
Letter paper, or adjust the sizing constants in the script for a different layout.

Each page has a small column,row coordinate in its bottom-left margin, without
parentheses. Columns count from left to right and rows from bottom to top.
For a 3 by 3 poster, the top-left page is 1,3, the top-right is 3,3, and the
bottom-left is 1,1.

This is a 5 sheet by 5 sheet landscape grid from a very high resolution image I bought from PorcupenWorks on Etsy. 

Example photo: https://github.com/user-attachments/assets/0ce94c1c-5eab-4231-bb0e-b947ade60bef


from setuptools import setup, find_packages

with open('VERSION', encoding='utf-8') as version_file:
    version = version_file.read().strip()

ocr_requirements = ["Pillow", "pytesseract"]
graph_requirements = ["matplotlib", "networkx"]

setup(
    name='sanskrit-grammar',
    version=version,
    packages=find_packages(exclude=["tests", "tests.*"]),
    extras_require={
        "ocr": ocr_requirements,
        "graph": graph_requirements,
        "all": ocr_requirements + graph_requirements,
    },
    author='Saurabh Chandra Patel',
    author_email='vsaurabhaec@gmail.com',
    description='Python module provides functions to handle and manipulate various aspects of Sanskrit grammar, including word generation, prefixes etc',
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/saurabhchandrapatel/sanskrit-grammar',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
    ],
    python_requires='>=3.9',
)

from setuptools import setup, find_packages

setup(
    name='apistudio',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'flask',
        'requests'
    ],
    entry_points={
        'console_scripts': [
            'apistudio=cli:main',
        ],
    },
)

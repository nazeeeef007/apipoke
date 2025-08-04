from setuptools import setup, find_packages

setup(
    name='apipoke',
    version='0.1.0',
    packages=find_packages(),
    py_modules=['apipoke'],
    install_requires=[
        'requests'
    ],
    entry_points={
        'console_scripts': [
            'apipoke=apipoke.core:poke',
        ],
    },
    author='Your Name',
    description='A CLI tool to quickly ping and inspect API endpoints.',
    classifiers=[
        'Programming Language :: Python :: 3',
    ],
    python_requires='>=3.6',
)

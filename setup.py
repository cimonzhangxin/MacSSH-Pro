#!/usr/bin/env python3
"""
Setup script for creating DMG package
"""

from setuptools import setup, find_packages
import os

APP = ['main.py']
DATA_FILES = [
    ('gui', ['gui/__init__.py', 'gui/main_window.py', 'gui/terminal_tab.py']),
    ('ssh_manager', ['ssh_manager/__init__.py', 'ssh_manager/session.py']),
]

OPTIONS = {
    'argv_emulation': True,
    'packages': find_packages(),
    'includes': ['PyQt5', 'paramiko', 'pysftp'],
}

setup(
    name='MacSSH-Pro',
    version='2.0.0',
    description='A powerful SSH terminal client for macOS',
    author='cimonzhangxin',
    packages=find_packages(),
    install_requires=[
        'PyQt5==5.15.9',
        'paramiko==3.3.1',
        'pysftp==0.2.9',
    ],
    entry_points={
        'console_scripts': [
            'macssh-pro=main:main',
        ],
    },
    options={'py2app': OPTIONS},
    setup_py_requires=['py2app'],
)

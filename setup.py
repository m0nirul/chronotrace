from setuptools import setup, find_packages

setup(
	name="chronotrace",
	version="0.1.0",
	description="Interactive CLI tool for visualizing and debugging code execution timelines.",
	long_description=open("README.md").read(),
	long_description_content_type="text/markdown",
	author="Your Name",
	author_email="your.email@example.com",
	url="https://github.com/yourusername/chronotrace",
	packages=find_packages(where="src"),
	package_dir={"": "src"},
	entry_points={
		"console_scripts": [
			"chronotrace=chronotrace.cli:main"
		]
	},
	install_requires=[
		"rich>=13.0.0",
		"click>=8.1.0",
		"psutil>=5.8.0"
	],
	python_requires=">=3.7",
	classifiers=[
		"Programming Language :: Python :: 3",
		"License :: OSI Approved :: MIT License",
		"Operating System :: OS Independent",
	],
	include_package_data=True
)

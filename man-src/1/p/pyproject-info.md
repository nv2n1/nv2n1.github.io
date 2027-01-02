---
title: "pyproject-info(1)"
name: "pyproject-info"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyproject-info/"
description: "pyproject-info – extract information from the given 'pyproject.toml' file"
---

<p><b>pyproject-info </b>- extract information from the given 'pyproject.toml' file <b></b></p> <h2>USAGE</h2>
<p>pyproject-info [OPTIONS] [PROJECT]</p> <h2>DESCRIPTION</h2>
<p>Pyproject-info extracts information from the given 'pyproject.toml' file and prints the JSON representation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-r</b>, <b>--resolve</b></b></dt> 
<dd>Resolve file key in project.readme and project.license (if present) to retrieve the content of the file.</dd> 
<dt><b><b>-i</b>, <b>--indent</b> INTEGER</b></dt> 
<dd>Add indentation to the JSON output.</dd> 
<dt><b><b>-f</b>, <b>--file</b> TEXT</b></dt> 
<dd>The ``pyproject.toml`` file.</dd> 
<dt><b><b>-P</b>, <b>--parser-class</b> TEXT</b></dt> 
<dd>The class to parse the 'pyproject.toml' file with. [default: pyproject_parser:PyProject]</dd> 
<dt><b><b>-T</b>, <b>--traceback</b></b></dt> 
<dd>Show the complete traceback on error.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show the help message and exit.</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Dominic Davis-Foste &lt;dominic@davis-foster.co.uk&gt;</p>
<p>This manual page was written by Josenison F. da Silva &lt;nilsonfsilva@hotmail.com&gt;</p>

---
title: "pyproject-fmt(1)"
name: "pyproject-fmt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyproject-fmt/"
description: "pyproject-fmt – Reformat the given 'pyproject.toml' file"
---

<p><b>pyproject-fmt </b>- Reformat the given 'pyproject.toml' file <b></b></p> <h2>USAGE</h2>
<p>pyproject-fmt [OPTIONS] [PROJECT]</p> <h2>DESCRIPTION</h2>
<p>pyproject-fmt is designed to reformat the provided 'pyproject.toml' file file via the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-E</b>, <b>--encoder-class</b> TEXT</b></dt> 
<dd>The class to encode the config to TOML with. [default: pyproject_parser:PyProjectTomlEncoder]</dd> 
<dt><b><b>-d</b>, <b>--show-diff</b></b></dt> 
<dd>Show a (coloured) diff of changes.</dd> 
<dt><b><b>--colour</b> / <b>--no-colour</b></b></dt> 
<dd>Whether to use coloured output.</dd> 
<dt><b><b>-P</b>, <b>--parser-class</b> TEXT</b></dt> 
<dd>The class to parse the 'pyproject.toml' file with. [default: pyproject_parser:PyProject]</dd> 
<dt><b><b>-T</b>, <b>--traceback</b></b></dt> 
<dd>Show the complete traceback on error.</dd> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Show the help message and exit.</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Dominic Davis-Foste &lt;dominic@davis-foster.co.uk&gt;</p>
<p>This manual page was written by Josenison F. da Silva &lt;nilsonfsilva@hotmail.com&gt;</p>

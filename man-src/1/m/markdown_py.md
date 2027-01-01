---

title: "markdown_py(1)"
name: "markdown_py"
section: "1"
letter: "m"
url: "/docs/linux/man/1-markdown_py/"
description: "markdown_py – a Python implementation of John Gruber's Markdown."
---

<p>markdown_py – a Python implementation of John Gruber's Markdown.</p>
 <h2>SYNOPSIS</h2>
<p>markdown_py [options] [INPUT_FILE]</p><pre><code>(STDIN is assumed if no INPUT_FILE is given)</code></pre><h2>DESCRIPTION</h2>
<p>Command-line Markdown compiler based on python-markdown module, with extensions support.</p>
<p><b>Deprecated!</b> Use <b>python3 -m markdown</b> instead, which accepts the same options.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the help message and exit.</dd> 
<dt><b>-f </b><i>OUTPUT_FILE</i>, <b>--file=</b><i>OUTPUT_FILE</i></dt> 
<dd>Write output to OUTPUT_FILE. Defaults to STDOUT.</dd> 
<dt><b>-e </b><i>ENCODING</i>, <b>--encoding=</b><i>ENCODING</i></dt> 
<dd>Encoding for input and output files.</dd> 
<dt><b>-o </b><i>OUTPUT_FORMAT</i>, <b>--output_format=</b><i>OUTPUT_FORMAT</i></dt> 
<dd>Use output format 'xhtml' (default) or 'html'.</dd> 
<dt><b>-n</b>, <b>--no_lazy_ol</b></dt> 
<dd>Observe number of first item of ordered lists.</dd> 
<dt><b>-x </b><i>EXTENSION</i>, <b>--extension=</b><i>EXTENSION</i></dt> 
<dd>Load extension EXTENSION.</dd> 
<dt><b>-c </b><i>CONFIG_FILE</i>, <b>--extension_configs=</b><i>CONFIG_FILE</i></dt> 
<dd>Read extension configurations from CONFIG_FILE. CONFIG_FILE must be of JSON or YAML format. YAML format requires python3-yaml package to be installed. The parsed JSON or YAML must result in a Python dictionary which would be accepted by the 'extension_configs' keyword on the markdown.Markdown class. The extensions must also be loaded with the --extension option.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress all warnings.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print all warnings.</dd> 
<dt><b>--noisy</b></dt> 
<dd>Print debug messages.</dd>
</dl>

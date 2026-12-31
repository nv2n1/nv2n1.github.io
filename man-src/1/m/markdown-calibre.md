---

title: "markdown-calibre(1)"
name: "markdown-calibre"
section: "1"
letter: "m"
url: "/docs/linux/man/1-markdown-calibre/"
description: "markdown-calibre – convert Markdown text to XHTML/HTML"
---

<p>markdown-calibre – convert Markdown text to XHTML/HTML</p> <h2>SYNOPSIS</h2>
<p>markdown-calibre [options] [INPUTFILE]</p><pre><code>(STDIN is assumed if no INPUTFILE is given)</code></pre><h2>DESCRIPTION</h2>
<p>A Python implementation of John Gruber's Markdown.</p>
<dl> 
 
<dd>https://python-markdown.github.io/</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-f</b> <i>OUTPUT_FILE</i>, <b>--file</b>=<i>OUTPUT_FILE</i></dt> 
<dd>Write output to <i>OUTPUT_FILE</i>. Defaults to STDOUT.</dd> 
<dt><b>-e</b> <i>ENCODING</i>, <b>--encoding</b>=<i>ENCODING</i></dt> 
<dd>Encoding for input and output files.</dd> 
<dt><b>-o</b> <i>OUTPUT_FORMAT</i>, <b>--output_format</b>=<i>OUTPUT_FORMAT</i></dt> 
<dd>Use output format 'xhtml' (default) or 'html'.</dd> 
<dt><b>-n</b>, <b>--no_lazy_ol</b></dt> 
<dd>Observe number of first item of ordered lists.</dd> 
<dt><b>-x</b> <i>EXTENSION</i>, <b>--extension</b>=<i>EXTENSION</i></dt> 
<dd>Load extension <i>EXTENSION</i>.</dd> 
<dt><b>-c</b> <i>CONFIG_FILE</i>, <b>--extension_configs</b>=<i>CONFIG_FILE</i></dt> 
<dd>Read extension configurations from <i>CONFIG_FILE</i>. <i>CONFIG_FILE</i> must be of JSON or YAML format. YAML format requires that a python YAML library be installed. The parsed JSON or YAML must result in a python dictionary which would be accepted by the 'extension_configs' keyword on the markdown.Markdown class. The extensions must also be loaded with the `--extension` option.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress all warnings.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print all warnings.</dd> 
<dt><b>--noisy</b></dt> 
<dd>Print debug messages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-calibre/">calibre</a></b>(1)</p>

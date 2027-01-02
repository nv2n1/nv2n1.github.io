---
title: "latexwalker(1)"
name: "latexwalker"
section: "1"
letter: "l"
url: "/docs/linux/man/1-latexwalker/"
description: "latexwalker – part of pylatexenc: simple LaTeX parser provider conversion to/from unicode"
---

<p>latexwalker – part of pylatexenc: simple LaTeX parser provider conversion to/from unicode</p> <h2>DESCRIPTION</h2>
<p>usage: latexwalker [--output-format FORMAT] [--json-indent NUMSPACES]</p>
<dl> 
 
<dd>[--json-compact] [--tolerant-parsing] [--no-tolerant-parsing] [-q] [-v] [--version] [--help] [--code LATEX_CODE] [FILE [FILE ...]]</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>Input files (if none specified, read from stdandard input)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>--output-format</b> FORMAT</dt> 
<dd>Requested output format for the node tree (&quot;human&quot; or &quot;json&quot;)</dd> 
<dt><b>--json-indent</b> NUMSPACES</dt> 
<dd>Indentation in JSON output (specify number of spaces per indentation level)</dd> 
<dt><b>--json-compact</b></dt> 
<dd>Output compact JSON</dd>
</dl>
<p><b>--tolerant-parsing</b></p>
<dl> 
<dt><b>--no-tolerant-parsing</b></dt> 
<dd>Tolerate syntax errors when parsing, and attempt to continue (default yes)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress warning messages</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose output</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Show this help information and exit</dd> 
<dt><b>--code</b> LATEX_CODE, <b>-c</b> LATEX_CODE</dt> 
<dd>Convert the given LATEX_CODE to unicode text instead of reading from FILE or standard input. You cannot specify FILEs if you use this option, and any standard input is ignored.</dd>
</dl> <h2>AUTHORS</h2><p> pylatexenc was primarily written by Philippe Faist.</p> <h2>SEE ALSO</h2><p> This script is part of pylatexenc. Full documentation for the pylatexenc suite <br/> can be consulted at https://pylatexenc.readthedocs.io .</p>

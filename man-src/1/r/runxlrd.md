---
title: "runxlrd(1)"
name: "runxlrd"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runxlrd/"
description: "runxlrd – extract data from Microsoft Excel spreadsheet files"
---

<p>runxlrd – extract data from Microsoft Excel spreadsheet files</p> <h2>SYNOPSIS</h2>
<pre><code>runxlrd [options] command [input-file-patterns]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>runxlrd</b> command.</p>
<p><b>runxlrd</b> offers a commandline interface to the Python xlrd module; it extracts data from Microsoft Excel spreadsheet files. For a complete list of options and commands, run <b>runxlrd</b> with <b>--help</b> arguments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show summary of options and exit.</dd> 
<dt><b>-l </b><i>logfilename</i></dt> 
<dd>Contains error messages.</dd> 
<dt><b>-v</b> <i>verbosity</i>, <b>--verbosity</b>=<i>verbosity</i></dt> 
<dd>Level of information and diagnostics provided.</dd> 
<dt><b>-m</b> <i>mmap</i>, <b>--mmap</b>=<i>mmap</i></dt> 
<dd>1: use mmap; 0: don't use mmap; -1: accept heuristic.</dd> 
<dt><b>-e</b> <i>encoding</i>, <b>--encoding</b>=<i>encoding</i></dt> 
<dd>Encoding override.</dd> 
<dt><b>-f</b> <i>formatting</i>, <b>--formatting</b>=<i>formatting</i></dt> 
<dd>0 (default): no fmt info 1: fmt info (all cells) 2: fmt info (margins trimmed).</dd> 
<dt><b>-g</b> <i>gc</i>, <b>--gc=gc</b></dt> 
<dd>0: auto gc enabled; 1: auto gc disabled, manual collect after each file; 2: no gc.</dd> 
<dt><b>-s</b> <i>onesheet</i>, <b>--onesheet</b>=<i>onesheet</i></dt> 
<dd>Restrict output to this sheet (name or index).</dd>
</dl> <h2>COMMANDS</h2>
<p>Main commands are</p>
<ul> <li><b>2rows</b></li> <li><b>3rows</b></li> <li><b>bench</b></li> <li><b>hdr</b></li> <li><b>labels</b></li> <li><b>names</b></li> <li><b>ov</b></li> <li><b>show</b></li> <li><b>version</b></li> <li><b>xfc</b></li>
</ul>
<p>See the xlrd API documentation for the meaning of these commands.</p> <h2>EXAMPLES</h2>
<p>To show the first, second and last rows of each sheet in each file, run</p>
<p><b>$ runxlrd 3rows *blah*.xls</b></p><p><br/>
Run</p><p><b>$ runxlrd -e koi8_r 3rows myfile.xls</b></p><p>to explicitly pass the needed codepage to xlrd, e.g. if the codepage record is missing, or if it exists but is wrong.</p><h2>SEE ALSO</h2>
<p>The xlrd API documentation, shipped in the file xlrd.html. <br/> The xlrd website ⟨URL: http://www.python-excel.org ⟩.</p> <h2>AUTHOR</h2>
<p>runxlrd was written by John Machin.</p>
<p>This manual page was written by Joost van Baal &lt;joostvb+debian@uvt.nl&gt;, for the Debian project (but may be used by others).</p>

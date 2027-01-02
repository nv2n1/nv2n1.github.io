---
title: "python3.14-coverage(1)"
name: "python3-14-coverage"
section: "1"
letter: "p"
url: "/docs/linux/man/1-python3-14-coverage/"
description: "python-coverage – measure code coverage of Python program execution"
---

<p>python-coverage - measure code coverage of Python program execution</p> <h2>SYNOPSIS</h2>
<pre><code>python-coverage command [ option ... ]
python-coverage help [ command ]</code></pre><h2>DESCRIPTION</h2>
<p><b>python-coverage</b> executes a Python program, measures which of its statements are executed and which are not, and reports these coverage measurements.</p> <h2>COMMAND OVERVIEW</h2> <dl> 
<dt><b><b>python-coverage</b> <b>annotate</b></b></dt> 
<dd>Annotate source files with execution information.</dd> 
<dt><b><b>python-coverage</b> <b>combine</b></b></dt> 
<dd>Combine a number of data files.</dd> 
<dt><b><b>python-coverage</b> <b>debug</b></b></dt> 
<dd>Display diagnostic information about the internals of this program.</dd> 
<dt><b><b>python-coverage</b> <b>erase</b></b></dt> 
<dd>Erase previously collected coverage data.</dd> 
<dt><b><b>python-coverage</b> <b>help</b></b></dt> 
<dd>Get help on using coverage.py.</dd> 
<dt><b><b>python-coverage</b> <b>html</b></b></dt> 
<dd>Create an HTML report.</dd> 
<dt><b><b>python-coverage</b> <b>report</b></b></dt> 
<dd>Report coverage stats on modules.</dd> 
<dt><b><b>python-coverage</b> <b>run</b></b></dt> 
<dd>Run a Python program and measure code execution.</dd> 
<dt><b><b>python-coverage</b> <b>xml</b></b></dt> 
<dd>Create an XML report of coverage results.</dd>
</dl><h2>GLOBAL OPTIONS</h2> <dl> 
<dt><b><b>--help</b>, <b>-h</b></b></dt> 
<dd>Describe how to use Coverage, in general or a command.</dd> 
<dt><b><b>--rcfile</b> <i>RCFILE</i></b></dt> 
<dd>Specify configuration file <i>RCFILE</i>. Defaults to <b>.coveragerc</b>.</dd> 
<dt><b><b>--omit</b> <i>PATTERN</i> ...</b></dt> 
<dd>Omit files when their filename matches one of these PATTERNs. Usually needs quoting on the command line.</dd> 
<dt><b><b>--include</b> <i>PATTERN</i> ...</b></dt> 
<dd>Include files only when their filename path matches one of these PATTERNs. Usually needs quoting on the command line.</dd>
</dl><h2>COMMAND REFERENCE</h2>
<p><b>annotate</b></p> <p>Options:</p>
<dl> 
<dt><b>-d <i>DIR</i>, --directory <i>DIR</i></b></dt> 
<dd>Write the output files to DIR.</dd> 
<dt><b>-i, --ignore-errors</b></dt> 
<dd>Ignore errors while reading source files.</dd>
</dl>
<p><b>combine</b> <i>PATH</i> <i>PATH</i> [ ... ]</p> <p>Combine data from multiple coverage files <i>PATH</i>, collected with <b>run -p</b>. The combined results are written to a single file representing the union of the data.</p><p><b>debug</b> <i>topic</i></p> <p>Display information on the internals of coverage.py, for diagnosing problems.</p><p>Topics are:</p> <ul> <li><i>data</i>, to show a summary of the collected data.</li> <li><i>sys</i>, to show installation information.</li>
</ul>
<p><b>erase</b></p> <p>Erase previously collected coverage data.</p><p><b>help</b> [ <i>command</i> ]</p> <p>Describe how to use Coverage.</p><p><b>html</b> [ <i>option</i> ... ] [ <i>MODULE</i> ... ]</p> <p>Create an HTML report of the coverage of each <i>MODULE</i> file. Each file gets its own page, with the source decorated to show executed, excluded, and missed lines.</p><p>Options:</p> <dl> 
<dt><b>-d <i>DIR</i>, --directory <i>DIR</i></b></dt> 
<dd>Write the output files to <i>DIR</i>.</dd> 
<dt><b>--title <i>TITLE</i></b></dt> 
<dd>Use the text string <i>TITLE</i> as the title on the HTML.</dd> 
<dt><b>--fail-under <i>MIN</i></b></dt> 
<dd>Exit with a status of 2 if the total coverage is less than <i>MIN</i>.</dd> 
<dt><b>-i, --ignore-errors</b></dt> 
<dd>Ignore errors while reading source files.</dd>
</dl>
<p><b>report</b> [ <i>option</i> ... ] [ <i>MODULE</i> ... ]</p> <p>Report coverage statistics on each <i>MODULE</i>.</p><p>Options:</p> <dl> 
<dt><b>--fail-under <i>MIN</i></b></dt> 
<dd>Exit with a status of 2 if the total coverage is less than <i>MIN</i>.</dd> 
<dt><b>-i, --ignore-errors</b></dt> 
<dd>Ignore errors while reading source files.</dd> 
<dt><b>-m, --show-missing</b></dt> 
<dd>Show line numbers of statements in each module that weren't executed.</dd>
</dl>
<p><b>run</b> [ <i>options</i> ... ] <i>PROGRAMFILE</i> [ <i>program_options</i> ]</p> <p>Run a Python program <i>PROGRAMFILE</i>, measuring code execution.</p><p>Options:</p> <dl> 
<dt><b>-a, --append</b></dt> 
<dd>Append coverage data to .coverage, otherwise it is started clean with each run.</dd> 
<dt><b>--branch</b></dt> 
<dd>Measure branch coverage in addition to statement coverage.</dd> 
<dt><b>--debug <i>DEBUGOPT</i>,...</b></dt> 
<dd>Debug options <i>DEBUGOPT</i>, separated by commas</dd> 
<dt><b>-L, --pylib</b></dt> 
<dd>Measure coverage even inside the Python installed library, which isn't done by default.</dd> 
<dt><b>-p, --parallel-mode</b></dt> 
<dd>Append the machine name, process id and random number to the <b>.coverage</b> data file name to simplify collecting data from many processes.</dd> 
<dt><b>--timid</b></dt> 
<dd>Use a simpler but slower trace method. Try this if you get seemingly impossible results!</dd> 
<dt><b>--source <i>SOURCE</i> ...</b></dt> 
<dd>A list of packages or directories of code to be measured.</dd>
</dl>
<p><b>xml</b> [ <i>options</i> ... ] [ <i>MODULES</i> ... ]</p> <p>Generate an XML report of coverage results on each <i>MODULE</i>.</p><p>Options:</p> <dl> 
<dt><b>--fail-under <i>MIN</i></b></dt> 
<dd>Exit with a status of 2 if the total coverage is less than <i>MIN</i>.</dd> 
<dt><b>-i, --ignore-errors</b></dt> 
<dd>Ignore errors while reading source files.</dd> 
<dt><b>-o <i>OUTFILE</i></b></dt> 
<dd>Write the XML report to <i>OUTFILE</i>. Defaults to <b>coverage.xml</b>.</dd>
</dl>
<h2>ENVIRONMENT VARIABLES</h2>
<p>COVERAGE_FILE</p> <p>Path to the file where coverage measurements are collected to and reported from. Default: <b>.coverage</b> in the current working directory.</p><p>COVERAGE_OPTIONS</p> <p>Space-separated series of command-line options to <b>python-coverage</b>. Default: empty.</p><h2>HISTORY</h2>
<p>The <b>python-coverage</b> command is a Python program which calls the <b>coverage</b> Python library to do all the work.</p>
<p>The library was originally developed by Gareth Rees, and is now developed by Ned Batchelder.</p>
<p>This manual page was written to document the <b>python-coverage</b> command for Debian. This is free software: you may copy, modify and/or distribute this work under the terms of the GNU General Public License, version 3 or later &lt;http://www.gnu.org/licenses/&gt; as published by the Free Software Foundation, version 3 or later. No warranty expressed or implied.</p>
<p>On Debian systems, the complete text of the GNU General Public License version 3 can be found in the file <i>/usr/share/common-licenses/GPL-3</i>.</p> <h2>Author</h2>
<p>Ben Finney &lt;ben+python@benfinney.id.au&gt;</p> <h2>Copyright</h2>
<p>Copyright © 2010–2017 Ben Finney &lt;bignose@debian.org&gt;</p>

---

title: "pycodestyle(1)"
name: "pycodestyle"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pycodestyle/"
description: "pycodestyle – A tool to check your Python code against some of the style conventions in PEP 8."
---

<p>pycodestyle – A tool to check your Python code against some of the style conventions in PEP 8.</p> <h2>SYNOPSIS</h2>
<pre><code>pycodestyle [options] input ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print status messages, or debug with <b>-vv</b></dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>report only file names, or nothing with <b>-qq</b></dd> 
<dt><b>--exclude</b>=<i>patterns</i></dt> 
<dd>exclude files or directories which match these comma separated patterns (default: .svn,CVS,.bzr,.hg,.git,__pycache__,.tox)</dd> 
<dt><b>--filename</b>=<i>patterns</i></dt> 
<dd>when parsing directories, only check filenames matching these comma separated patterns (default: *.py)</dd> 
<dt><b>--select</b>=<i>errors</i></dt> 
<dd>select errors and warning (e.g. E,W6)</dd> 
<dt><b>--ignore</b>=<i>errors</i></dt> 
<dd>skip errors and warnings (e.g. E4,W) (default: E121,E123,E126,E226,E24,E704,W503)</dd> 
<dt><b>--first</b></dt> 
<dd>show first occurrence of each error</dd> 
<dt><b>-r</b>, <b>--repeat</b></dt> 
<dd>(obsolete) show all occurrences of the same error</dd> 
<dt><b>--show-source</b></dt> 
<dd>show source code for each error</dd> 
<dt><b>--show-pep8</b></dt> 
<dd>show text of PEP 8 for each error (implies --first)</dd> 
<dt><b>--statistics</b></dt> 
<dd>count errors and warnings</dd> 
<dt><b>--count</b></dt> 
<dd>print total number of errors and warnings to standard error and set exit code to 1 if total is not null</dd> 
<dt><b>--max-line-length</b>=<i>n</i></dt> 
<dd>set maximum allowed line length (default: 79)</dd> 
<dt><b>--hang-closing</b></dt> 
<dd>hang closing bracket instead of matching indentation of opening bracket's line</dd> 
<dt><b>--format</b>=<i>format</i></dt> 
<dd>set the error format [default|pylint|&lt;custom&gt;]</dd> 
<dt><b>--diff</b></dt> 
<dd>report only lines changed according to the unified diff received on STDIN</dd> 
<dt><b>--benchmark</b></dt> 
<dd>measure processing speed</dd> 
<dt><b>--config</b>=<i>path</i></dt> 
<dd>user config file location (default: $HOME/.config/pycodestyle)</dd>
</dl> <h2>USAGE EXAMPLES</h2>
<dl> 
<dt>Display how often each error was found:</dt> 
<dd> <p>% pycodestyle --statistics -qq example/lib/</p> </dd> 
<dt>Show source code and more verbose explanation from PEP 8:</dt> 
<dd> <p>% pycodestyle --show-source --show-pep8 foo.py</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by David Watson &lt;dwatson@debian.org&gt;, Michael Prokop &lt;mika@debian.org&gt; and Ondřej Nový &lt;onovy@debian.org&gt;.</p>

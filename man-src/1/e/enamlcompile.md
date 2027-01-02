---
title: "enamlcompile(1)"
name: "enamlcompile"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enamlcompile/"
description: "enamlcompile – Byte compile Enaml source files"
---

<p>enamlcompile – Byte compile Enaml source files</p> <h2>SYNOPSIS</h2>
<pre><code>enamlcompile [-V VERSION_RANGE] [-p PACKAGE] [DIR_OF_FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Wrapper around the &quot;enaml.compile&quot; module to byte-compile Enaml files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose mode</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Be quiet</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force the rebuild of the byte-code files, even if the files already exists</dd> 
<dt><b>-p</b> <i>PACKAGE</i>, <b>--package=</b><i>PACKAGE</i></dt> 
<dd>Specify Debian package name to whose files should be bytecompiled</dd> 
<dt><b>-V</b> <i>VERSION_RANGE</i></dt> 
<dd>Force Enaml source files from private module directories to be bytecompiled with the Python 3 versions matching the given range, regardless of the default Python 3 version in the system. <p>If there are no other options, bytecompile all Enaml source files from public module directories for the installed Python 3 versions that match the given range.</p> <p><i>VERSION_RANGE</i> examples:</p> </dd>
</dl> <dl> 
<dt>3.1</dt> 
<dd>version 3.1 only</dd> 
<dt>&quot;3.1-&quot;</dt> 
<dd>version 3.1 or newer</dd> 
<dt>&quot;3.1-3.3&quot;</dt> 
<dd>version 3.1 or 3.2</dd> 
<dt>-4.0</dt> 
<dd>all supported 3.X versions</dd>
</dl>  <h2>EXAMPLES</h2>
<pre>  enamlcompile -p python3-foo
</pre>
<p>Byte-compile enaml files from package's public files. The Python version is automatically detected from the file path.</p>

<pre>  enamlcompile -p python3-foo /usr/share/foo
</pre>
<p>Byte-compile enaml files form package's private files for all installed Python versions.</p>

<pre>  enamlcompile -V 3.11 /usr/lib/python3/
</pre>
<p>Byte-compile all enaml files for Python 3.11.</p>

<pre>  enamlcompile -V 3.9-3.11 /usr/lib/foo/bar.enaml
</pre>
<p>Byte-compile the given enaml file for Python 3.9 and Python 3.10 only.</p>

<pre>  enamlcompile -V 3.9- /usr/lib/python3/
</pre>
<p>Byte-compile all enaml files for all installed Python version greater then 3.9.</p> <h2>AUTHOR</h2>
<p>Alexander Sulfrian, 2025</p>

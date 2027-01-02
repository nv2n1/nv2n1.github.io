---
title: "enamlclean(1)"
name: "enamlclean"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enamlclean/"
description: "enamlclean – Remove .enamlc files"
---

<p>enamlclean – Remove .enamlc files</p> <h2>SYNOPSIS</h2>
<pre><code>enamlclean [-V VERSION] [-p PACKAGE] [DIR_OF_FILE]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose mode</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Be quiet</dd> 
<dt><b>-p</b> <i>PACKAGE</i>, <b>--package=</b><i>PACKAGE</i></dt> 
<dd>Specify Debian package name to clean (combining with <i>DIR_OR_FILE</i> will additionally limit the list of files)</dd> 
<dt><b>-V</b> <i>VERSION</i></dt> 
<dd>Specify the Python version to clean</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  enamlclean -p python3-foo
</pre>
<p>Remove all .enamlc files and __enamlcache__ directories from the package <i>python3-foo</i>.</p>

<pre>  enamlclean -V 3.11 /usr/lib/python3/
</pre>
<p>Remove all .enamlc files for python 3.11 only.</p>

<pre>  enamlclean -V 3.11 /usr/lib/foo/bar.enaml
</pre>
<p>Remove /usr/lib/foo/__enamlcache__/bar.enaml-cpython-311-*.enamlc.</p>

<pre>  enamlclean /usr/lib/python3/
</pre>
<p>Remove all .enamlc files and __enamlcache__ directories for Python 3.</p> <h2>AUTHOR</h2>
<p>Alexander Sulfrian, 2025</p>

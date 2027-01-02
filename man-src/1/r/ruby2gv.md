---
title: "ruby2gv(1)"
name: "ruby2gv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ruby2gv/"
description: "ruby2gv – create a dependency graph from a ruby script"
---

<p><b>ruby2gv</b> - create a dependency graph from a ruby script</p> <h2>SYNOPSIS</h2>
<pre><code>ruby2gv [-Tformat] [-ofile] [-h] [-V] script</code></pre><h2>DESCRIPTION</h2>
<p><b>ruby2gv</b> is a simple tool that allows you to create a dependency graph from a ruby script.</p>
<p>See &lt;/usr/share/doc/ruby-graphviz/&gt; for more details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-T</b>, <b>--output-format</b> [<i>format</i>]</dt> 
<dd>Output format (default: png)</dd> 
<dt><b>-o</b>, <b>--output-file</b> [<i>file</i>]</dt> 
<dd>Path to output image file (default: STDOUT)</dd> 
<dt><b>-p</b>, <b>--path</b></dt> 
<dd>Graphviz path</dd> 
<dt><b>-u</b>, <b>--use</b> [<i>PROGRAM</i>]</dt> 
<dd>Program to use (default: dot)</dd> 
<dt><b>-s</b>, <b>--stop</b> <i>LIB</i>[,<i>LIB</i>[, ...]]</dt> 
<dd>Stop on libs</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this usage message</dd>
</dl> <h2>EXAMPLE</h2>
<pre>ruby2gv -Tpng -oruby2gv.png /usr/bin/ruby2gv</pre> <h2>AUTHOR</h2>
<p>Copyright 2004-2013 Gregoire Lejeune</p>
<p>This manual page is written by Praveen Arimbrathodiyl <i>praveen@debian.org</i> for Debian GNU System (GNU/Linux, GNU/kFreeBSD, GNU/Hurd).</p>

---
title: "rep-config(1)"
name: "rep-config"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rep-config/"
description: "rep-config – script to get information about the installed version of LIBREP"
---

<p>rep-config – script to get information about the installed version of LIBREP</p> <h2>SYNOPSIS</h2>
<pre><code>rep-config [ --execdir ] [ --libs ] [ --cflags ] [ --version ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rep-config</b> is a tool that is used to determine the compiler and linker flags that should be used to compile and link programs that use <i>LIBREP</i> library.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--execdir</b></dt> 
<dd>Print the path where lisp files are installed.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>LIBREP</i> program.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>LIBREP</i> program.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>LIBREP</i> on the standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>John</i> <i>Harper</i> available via the <b>Info</b> system.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat &lt;marillat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>

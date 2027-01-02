---
title: "pyuic5(1)"
name: "pyuic5"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyuic5/"
description: "pyuic5 – compile Qt5 user interfaces to Python code"
---

<p>pyuic5 – compile Qt5 user interfaces to Python code</p> <h2>SYNOPSIS</h2>
<pre><code>pyuic5 [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>pyuic5</b> takes a Qt5 user interface description file and compiles it to Python code. It can also show a preview of the user interface.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a summary of the options.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the pyuic and Qt version numbers and exit.</dd> 
<dt><b>-p</b>, <b>--preview</b></dt> 
<dd>Show a preview of the UI instead of generating Python code.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>Write the generated Python code to <i>FILE</i> instead of stdout.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Show detailed debugging information about the UI generation process.</dd> 
<dt><b>-x</b>, <b>--execute</b></dt> 
<dd>Generate extra code to test and display the class when executed as a script.</dd> 
<dt><b>-i</b>, <b>--indent</b>=<i>NUM</i></dt> 
<dd>Set the indentation width to <i>NUM</i> spaces. A TAB character will be used if <i>NUM</i> is 0 (default: 4).  </dd>
</dl> <h2>CODE GENERATION OPTIONS</h2>
<dl> 
<dt><b>--import-from</b>=<i>PACKAGE</i></dt> 
<dd>Generate imports of pyrcc5 generated modules in the style &quot;from <i>PACKAGE</i> import ...&quot;.</dd> 
<dt><b>--from-imports</b></dt> 
<dd>The equivalent of &quot;--import-from=.&quot;.</dd> 
<dt><b>--resource-suffix</b>=<i>SUFFIX</i></dt> 
<dd>Append <i>SUFFIX</i> to the basename of resource files (default: _rc).  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written for Debian GNU/Linux by Torsten Marek &lt;shlomme@debian.org&gt;, but may freely be used by others.</p>

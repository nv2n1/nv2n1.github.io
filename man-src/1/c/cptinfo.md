---

title: "cptinfo(1)"
name: "cptinfo"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cptinfo/"
description: "cptinfo – print summary information on GMT colour palette table (cpt) files."
---

<p> cptinfo &#8211; print summary information on GMT colour palette table (cpt) files. </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>cptinfo</code> [-c] [-h] [-o&nbsp;<i>file</i>] [-p] [-v] [-V] [<i>file</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The <code>cptinfo</code> utility prints summary information on the colour palette table (cpt) file which is its input. </dd>
<p> The program will read from stdin if a file is not specified as the final argument, and write to stdout if the <code>-o</code> option is not specified.</p>
<h2>OPTIONS</h2>
<p> <code>-c</code>, <code>--csv</code></p>
<dl>
<dd> Output in a comma separated value format, suitable for easy parsing by other programs.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Brief help.</dd></dl>
<p> <code>-o</code>, <code>--output</code> <i>file</i></p>
<dl>
<dd> Write the output to <i>file</i>, rather than stdout.</dd></dl>
<p> <code>-p</code>, <code>--plain</code></p>
<dl>
<dd> Output in a plain human-readable format.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Verbose operation.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Version information.</dd></dl>
<h2>AUTHOR</h2>
<p> J.J. Green</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gmt/">GMT</a></code>(1). </p>

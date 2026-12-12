---

title: "cptsvg(1)"
name: "cptsvg"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cptsvg/"
description: "cptsvg – convert GMT colour palette tables (cpt) to SVG gradients."
---

<p> cptsvg &#8211; convert GMT colour palette tables (cpt) to SVG gradients. </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>cptsvg</code> [-g&nbsp;<i>geometry</i>] [-h] [-o&nbsp;<i>file</i>] [-p] [-v] [-V] [<i>file</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The <code>cptsvg</code> utility converts the colour palette table (cpt) files used by <code><a href="/docs/linux/man/1-gmt/">GMT</a></code>(1) to the gradients in the Scalar Vector Graphics (SVG) format. </dd>
<p> The program will read from stdin if a file is not specified as the final argument, and write to stdout if the <code>-o</code> option is not specified. </p>
<p> The output is formatted for machines to read, rather than humans. A post-processor such as <code><a href="/docs/linux/man/1-tidy/">tidy</a></code>(1) could be used in the latter case.</p>
<h2>OPTIONS</h2>
<p> <code>-g</code>, <code>--geometry</code> <i>width</i>x<i>height</i></p>
<dl>
<dd> Specify the size of the SVG preview in pixels.</dd></dl>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Brief help.</dd></dl>
<p> <code>-o</code>, <code>--output</code> <i>file</i></p>
<dl>
<dd> Write the output to <i>file</i>, rather than stdout.</dd></dl>
<p> <code>-p</code>, <code>--preview</code></p>
<dl>
<dd> Include a preview in the SVG output. See also the <code>--geometry</code> option.</dd></dl>
<p> <code>-v</code>, <code>--verbose</code></p>
<dl>
<dd> Verbose operation.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Version information.</dd></dl>
<h2>EXAMPLES</h2>
<p> Create a machine-readable SVG file: </p>
<dl>
<dd>
<pre>
  cptsvg -v -o new.svg old.cpt
</pre>
</dd></dl>
<p> Create a human-readable SVG file with a preview: </p>
<dl>
<dd>
<pre>
  cptsvg -p old.cpt | tidy -xml -indent -o new.svg
</pre>
</dd></dl>
<h2>AUTHOR</h2>
<p> J.J. Green</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gmt/">GMT</a></code>(1), <code><a href="/docs/linux/man/1-tidy/">tidy</a></code>(1). </p>

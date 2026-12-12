---

title: "exo-csource(1)"
name: "exo-csource"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exo-csource/"
description: "exo-csource – C code generation utility for arbitrary data"
---

<p> exo-csource &#8211; C code generation utility for arbitrary data </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>exo-csource</code> [options] [file]</dt>
<dt> <code>exo-csource</code> [options] &#8211;build-list [[name]&nbsp;[file]&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>exo-csource</code></p>
<dd>is a small utility that generates C code containing arbitrary data, useful for compiling texts or other data directly into programs.</dd>
<h2>INVOCATION</h2>
<p> <code>exo-csource</code> either takes as input one file name to generate code for, or, using the <code>--build-list</code> option, a list of (<i>name</i>, <i>file</i>) pairs to generate code for a list of images into named variables.</p>
<h3>Options</h3>
<p> <code>-h</code>, <code>--help</code></p>
<dl>
<dd> Print brief help and exit.</dd></dl>
<p> <code>-v</code>, <code>--version</code></p>
<dl>
<dd> Print version information and exit.</dd></dl>
<p> <code>--extern</code></p>
<dl>
<dd> Generate extern symbols.</dd></dl>
<p> <code>--static</code></p>
<dl>
<dd> Generate static symbols (default).</dd></dl>
<p> <code>--name=identifier</code></p>
<dl>
<dd> Specifies the <i>identifier</i> name (prefix) for the generated variables (only used if <code>--build-list</code> was not specified as well).</dd></dl>
<p> <code>--build-list</code></p>
<dl>
<dd> Enables (<i>name</i>, <i>file</i>) pair parsing mode.</dd></dl>
<p> <code>--output=identifier</code></p>
<dl>
<dd> Prints the output to <i>identifier</i> instead of stdout (only used if <code>--build-list</code> was not specified as well).</dd></dl>
<h2>SEE ALSO</h2>
<p> The <code>gdk-pixbuf-csource</code> utility which ships with the Gtk+ distribution, available from m[blue]<code><a rel="nofollow" href="http://www.gtk.org">www.gtk.org</a></code>m[][1].</p>
<h2>AUTHOR</h2>
<p> <code>exo-csource</code> was written by Benedikt Meurer &lt;benny [at] xfce.org&gt;. </p>
<p> This manual page was provided by Benedikt Meurer &lt;benny [at] xfce.org&gt;.</p>
<h2>NOTES</h2>
<dl>
<dt> 1.</dt>
<dd> <a rel="nofollow" href="http://www.gtk.org">www.gtk.org</a></dd>
<dl>
<dd> <a rel="nofollow" href="http://www.gtk.org">http://www.gtk.org</a></dd></dl>
</dl>

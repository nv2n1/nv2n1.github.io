---

title: "xdt-csource(1)"
name: "xdt-csource"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xdt-csource/"
description: "xdt-csource – C code generation utility for arbitrary data"
---

<p>xdt-csource – C code generation utility for arbitrary data</p> <h2>SYNOPSIS</h2>
<p>xdt-csource [options] [file]</p><p>xdt-csource [options] --build-list [[name] [file]...]</p><h2>DESCRIPTION</h2>
<p><b>xdt-csource</b> is a small utility that generates C code containing arbitrary data, useful for compiling texts or other data directly into programs. It supersedes exo-csource.</p> <h2>INVOCATION</h2>
<p><b>xdt-csource</b> either takes as input one file name to generate code for, or, using the <b>--build-list</b> option, a list of (<i>name</i>, <i>file</i>) pairs to generate code for a list of images into named variables.</p> <h3>Options</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Print brief help and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version information and exit.</p>
<p><b>--extern</b></p>
<p>Generate extern symbols.</p>
<p><b>--static</b></p>
<p>Generate static symbols (default).</p>
<p><b>--name=identifier</b></p>
<p>Specifies the <i>identifier</i> name (prefix) for the generated variables (only used if <b>--build-list</b> was not specified as well).</p>
<p><b>--build-list</b></p>
<p>Enables (<i>name</i>, <i>file</i>) pair parsing mode.</p>
<p><b>--strip-comments</b></p>
<p>Remove comments from XML files</p>
<p><b>--strip-content</b></p>
<p>Remove node contents from XML files</p>
<p><b>--output=identifier</b></p>
<p>Prints the output to <i>identifier</i> instead of stdout (only used if <b>--build-list</b> was not specified as well).</p> <h2>SEE ALSO</h2>
<p>The <b>gdk-pixbuf-csource</b> utility which ships with the Gtk+ distribution, available from <b>www.gtk.org</b>[1].</p> <h2>AUTHOR</h2>
<p>Original program <b>exo-csource</b> was written by Benedikt Meurer &lt;benny@xfce.org&gt;. <b>xdt-csource</b> supersedes it.</p>
<p>This manual page was provided by the Xfce Development Team &lt;xfce4-dev@xfce.org&gt;.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>www.gtk.org</dd>
</dl>
<p>https://www.gtk.org</p>

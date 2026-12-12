---

title: "xml2-config(1)"
name: "xml2-config"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2-config/"
description: "xml-config – script to get information about the installed version of GNOME-XML"
---

<p> xml-config &#8211; script to get information about the installed version of GNOME-XML </p>
<h2>SYNOPSIS</h2>
<p> <code>xml-config</code> [--prefix<i>[=DIR]</i>] [--libs] [--cflags] [--version] [--help]</p>
<h2>DESCRIPTION</h2>
<p> <i>xml-config</i> is a tool that is used to determine the compile and linker flags that should be used to compile and link programs that use <i>GNOME-XML</i>.</p>
<h2>OPTIONS</h2>
<p> <i>xml-config</i> accepts the following options:</p>
<dl>
<dt><code>--version</code></dt>
<dd> Print the currently installed version of <i>GNOME-XML</i> on the standard output.</dd>
<dt><code>--libs</code></dt>
<dd> Print the linker flags that are necessary to link a <i>GNOME-XML</i> program. Add --dynamic after --libs to print only shared library linking information.</dd>
<dt><code>--cflags</code></dt>
<dd> Print the compiler flags that are necessary to compile a <i>GNOME-XML</i> program.</dd>
<dt><code>--prefix=PREFIX</code></dt>
<dd> If specified, use PREFIX instead of the installation prefix that <i>GNOME-XML</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd></dl>
<h2>AUTHOR</h2>
<p> This manual page was written by Fredrik Hallenberg &lt;hallon [at] lysator.liu.se&gt;, for the Debian GNU/linux system (but may be used by others). </p>

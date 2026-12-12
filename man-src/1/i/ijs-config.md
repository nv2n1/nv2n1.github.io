---

title: "ijs-config(1)"
name: "ijs-config"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ijs-config/"
description: "ijs-config – script to get information about the installed version of ijs"
---

<p> ijs-config &#8211; script to get information about the installed version of ijs </p>
<h2>SYNOPSIS</h2>
<p> <code>ijs-config</code> [--prefix<i>[=DIR]</i>] [--exec-prefix<i>[=DIR]</i>] [--version] [--libs] [--cflags]</p>
<h2>DESCRIPTION</h2>
<p> <i>ijs-config</i> is a program that is used to determine the compiler and linker flags that should be used to compile and link programs that use <i>IJS</i>.</p>
<h2>OPTIONS</h2>
<p> This program follows the usual GNU command line syntax, with long options starting with two dashes (`-&#8216;). A summary of options is included below.</p>
<dl>
<dt><code>--help</code></dt>
<dd> Show summary of options. This may list additional advanced package configuration options not detailed in this manual page.</dd>
<dt><code>--version</code></dt>
<dd> Show installed libijs version.</dd>
<dt><code>--libs</code></dt>
<dd> Print the linker flags that are necessary to link an <i>IJS</i> program.</dd>
<dt><code>--cflags</code></dt>
<dd> Print the compiler flags that are necessary to compile an <i>IJS</i> program.</dd>
<dt><code>--prefix=PREFIX</code></dt>
<dd> If specified, use PREFIX instead of the installation prefix that <i>IJS</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd>
<dt><code>--exec-prefix=PREFIX</code></dt>
<dd> If specified, use PREFIX instead of the installation exec prefix that <i>IJS</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd></dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-gtk-config/">gtk-config</a></code>(1)</p>
<h2>AUTHOR</h2>
<p> This manual page was written by Roger Leigh <i>&lt;rleigh [at] debian.org&gt;</i>, originally for the Debian GNU/Linux system. </p>

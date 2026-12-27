---
title: "gi-compile-repository(1)"
name: "gi-compile-repository"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gi-compile-repository/"
description: "gi-compile-repository – Typelib compiler"
---

<p>gi-compile-repository - Typelib compiler</p> <h2>SYNOPSIS</h2>
<pre><code>gi-compile-repository [OPTION…] GIRFILE</code></pre><h2>DESCRIPTION</h2>
<p>gi-compile-repository converts one or more GIR files into one or more typelibs. The output will be written to standard output unless the <b>--output</b> is specified.</p>
<p>On Debian-derived systems, each architecture provides a version of <b>gi-compile-repository</b> prefixed with the <i>DEB_HOST_GNU_TYPE</i> from <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), for example <b>arm-linux-gnueabihf-gi-compile-repository</b>. These architecture-prefixed names use appropriate search paths for the given architecture, and should be used when cross-compiling. Please see &lt;file:///usr/share/doc/gobject-introspection/README.Debian.gz&gt; for more details.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--help</b></b></dt> 
<dd>Show help options.</dd> 
<dt><b><b>--output</b> <i>FILENAME</i>, <b>-o</b> <i>FILENAME</i></b></dt> 
<dd>Save the resulting output in <i>FILENAME</i>.</dd> 
<dt><b><b>--verbose</b></b></dt> 
<dd>Show verbose messages.</dd> 
<dt><b><b>--debug</b></b></dt> 
<dd>Show debug messages.</dd> 
<dt><b><b>--includedir</b> <i>DIRECTORY</i></b></dt> 
<dd>Add <i>DIRECTORY</i> to the search path for GIR XML. This option can be used more than once. The first <i>DIRECTORY</i> on the command-line will be searched first (highest precedence).</dd> 
<dt><b><b>--shared-library</b> <i>FILENAME</i>, <b>-l</b> <i>FILENAME</i></b></dt> 
<dd>Specifies the shared library where the symbols in the typelib can be found. The name of the library should not contain the ending shared library suffix. This option can be used more than once, for typelibs that describe more than one shared library.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show program’s version number and exit.</dd>
</dl><h2>EXAMPLE</h2> <dl> 
<dt><b>::</b></dt> 
<dd>$ gi-compile-repository -o Gio-2.0.typelib /usr/share/gir-1.0/Gio-2.0.gir</dd>
</dl><h2>BUGS</h2>
<p>Report bugs at &lt;https://gitlab.gnome.org/GNOME/glib/-/issues&gt;</p> <h2>HOMEPAGE and CONTACT</h2>
<p>&lt;https://gi.readthedocs.io/&gt;</p> <h2>AUTHORS</h2>
<p>Matthias Clasen</p>

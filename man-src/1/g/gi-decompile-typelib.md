---
title: "gi-decompile-typelib(1)"
name: "gi-decompile-typelib"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gi-decompile-typelib/"
description: "gi-decompile-typelib – Typelib decompiler"
---

<p>gi-decompile-typelib - Typelib decompiler</p> <h2>SYNOPSIS</h2>
<pre><code>gi-decompile-typelib [OPTION…] TYPELIB [TYPELIB…]</code></pre><h2>DESCRIPTION</h2>
<p>gi-decompile-typelib is a GIR decompiler, using the repository API. It generates GIR XML files from the compiled binary typelib format. The output will be written to standard output unless the <b>--output</b> is specified.</p>
<p>The binary typelib format stores a subset of the information available in GIR XML, so not all typelibs can be decompiled in this way, and the resulting GIR XML might be incomplete.</p>
<p>Normally, GIR XML should be generated from source code, headers and shared libraries using <a href="/docs/linux/man/1-g-ir-scanner/">g-ir-scanner</a>(1) &lt;man:<a href="/docs/linux/man/1-g-ir-scanner/">g-ir-scanner</a>(1)&gt; instead of using this tool.</p>
<p>On Debian-derived systems, each architecture provides a version of <b>gi-decompile-typelib</b> prefixed with the <i>DEB_HOST_GNU_TYPE</i> from <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), for example <b>arm-linux-gnueabihf-gi-decompile-typelib</b>. These architecture-prefixed names use appropriate search paths for the given architecture, and should be used when cross-compiling. Please see &lt;file:///usr/share/doc/gobject-introspection/README.Debian.gz&gt; for more details.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--help</b></b></dt> 
<dd>Show help options.</dd> 
<dt><b><b>--output</b> <i>FILENAME</i>, <b>-o</b> <i>FILENAME</i></b></dt> 
<dd>Save the resulting output in <i>FILENAME</i>.</dd> 
<dt><b><b>--includedir</b> <i>DIRECTORY</i></b></dt> 
<dd>Add <i>DIRECTORY</i> to the search path for typelibs. This option can be used more than once. The first <i>DIRECTORY</i> on the command-line will be searched first (highest precedence).</dd> 
<dt><b><b>--all</b></b></dt> 
<dd>Show all available information.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show program’s version number and exit.</dd>
</dl><h2>EXAMPLE</h2> <dl> 
<dt><b>::</b></dt> 
<dd>$ libdir=/usr/lib/x86_64-linux-gnu # or /usr/lib64 or similar $ gi-decompile-typelib -o Gio-2.0.gir</dd>
</dl>
<dl> 
<dt>System Message: ERROR/3 (../../../docs/reference/girepository/gi-decompile-typelib.rst:, line 93)</dt> 
<dd>Unexpected indentation.</dd>
</dl> <p>$libdir/girepository-1.0/Gio-2.0.typelib</p><p>$ diff -u /usr/share/gir-1.0/Gio-2.0.gir Gio-2.0.gir</p><p>You will see that the original GIR XML contains much more information than the decompiled typelib.</p> <h2>BUGS</h2>
<p>Report bugs at &lt;https://gitlab.gnome.org/GNOME/glib/-/issues&gt;</p> <h2>HOMEPAGE and CONTACT</h2>
<p>&lt;https://gi.readthedocs.io/&gt;</p> <h2>AUTHORS</h2>
<p>Matthias Clasen</p>

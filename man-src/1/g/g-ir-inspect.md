---
title: "g-ir-inspect(1)"
name: "g-ir-inspect"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-ir-inspect/"
description: "g-ir-inspect – Typelib inspection tool"
---

<p>g-ir-inspect - Typelib inspection tool</p> <h2>SYNOPSIS</h2>
<pre><code>g-ir-inspect [OPTION…] --print-shlibs NAMESPACE
g-ir-inspect [OPTION…] --print-typelibs NAMESPACE</code></pre><h2>DESCRIPTION</h2>
<p><b>g-ir-inspect</b> displays information about GObject-Introspection binary typelib files. In GLib 2.80 and later versions, it is superseded by <a href="/docs/linux/man/1-gi-inspect-typelib/">gi-inspect-typelib</a>(1) &lt;man:<a href="/docs/linux/man/1-gi-inspect-typelib/">gi-inspect-typelib</a>(1)&gt;.</p>
<p>On Debian-derived systems, each architecture provides a version of <b>g-ir-inspect</b> prefixed with the <i>DEB_HOST_GNU_TYPE</i> from <b><a href="/docs/linux/man/1-dpkg-architecture/">dpkg-architecture</a></b>(1), for example <b>arm-linux-gnueabihf-g-ir-inspect</b>. These architecture-prefixed names use appropriate search paths for the given architecture, and should be used when cross-compiling. Please see &lt;file:///usr/share/doc/gobject-introspection/README.Debian.gz&gt; for more details.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--print-shlibs</b></b></dt> 
<dd>Show the shared libraries that implement the <i>NAMESPACE</i>.</dd> 
<dt><b><b>--print-typelibs</b></b></dt> 
<dd>Show the other typelibs that the <i>NAMESPACE</i> depends on.</dd> 
<dt><b><b>--version</b> <i>VERSION</i></b></dt> 
<dd>The version of each <i>NAMESPACE</i> to inspect. For example, the version of <b>Gio-2.0.typelib</b> is <b>2.0</b>. If not specified, use the newest available version if there is more than one installed.</dd>
</dl><h2>EXAMPLE</h2>
<p>On Linux, the <b>Gio-2.0</b> typelib is implemented by <b>libgio-2.0.so.0</b>:</p> 
<pre>$ g-ir-inspect --version 2.0 --print-shlibs Gio
shlib: libgio-2.0.so.0
</pre>
<p>and it depends on GObject-2.0, GLib-2.0 and GModule-2.0:</p> 
<pre>$ g-ir-inspect --version 2.0 --print-typelibs Gio
typelib: GObject-2.0
typelib: GLib-2.0
typelib: GModule-2.0
</pre>

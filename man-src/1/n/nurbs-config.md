---
title: "nurbs-config(1)"
name: "nurbs-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nurbs-config/"
description: "nurbs++-config – script to get information about the installed version of nurbs++"
---

<p>nurbs++-config &#8211; script to get information about the installed version of nurbs++</p>
<h2>Synopsis</h2>
<p><code>nurbs++-config</code> [--prefix<i>[=DIR]</i>] [--exec-prefix<i>[=DIR]</i>] [--version] [--libs] [--cflags]</p>
<h2>Description</h2>
<p><i>nurbs++-config</i> is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use <i>nurbs++</i>. It is also used internally to the .m4 macros for GNU autoconf that are included with <i>nurbs++</i>.</p>
<h2>Options</h2>
<p><i>nurbs++-config</i> accepts the following options:</p>
<dl COMPACT>
<dt><code>--version</code></dt>
<dd>Print the currently installed version of <i>nurbs++</i> on the standard output.</dd>
<dt><code>--libs</code></dt>
<dd>Print the linker flags that are necessary to link a <i>nurbs++</i> program.</dd>
<dt><code>--cflags</code></dt>
<dd>Print the compiler flags that are necessary to compile a <i>nurbs++</i> program.</dd>
<dt><code>--prefix</code></dt>
<dd>Print the prefix with which <i>nurbs++</i> was compiled.</dd>
<dt><code>--prefix=PREFIX</code></dt>
<dd>If specified, use PREFIX instead of the installation prefix that <i>nurbs++</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd>
<dt><code>--exec-prefix</code></dt>
<dd>Print the exec-prefix with which <i>nurbs++</i> was compiled.</dd>
<dt><code>--exec-prefix=PREFIX</code></dt>
<dd>If specified, use PREFIX instead of the installation exec prefix that <i>nurbs++</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd></dl>
<h2>Copyright</h2>
<p>NURBS++ Copyright &#169; 1996-2002 by Philppe Lavoie &lt;philosophil [at] users.sourceforge.net&gt; </p>
<p> This software is under the LGPL. You can find a copy of the LGPL somewhere on the net, most likely at <a rel="nofollow" href="http://www.gnu.org.">http://www.gnu.org.</a></p>
<h2>Author</h2>
<p>This manpage is an almost word-for-word copy of the cppunit-config which in turn is an almost word-for-word copy of the gtk-config manpage, written by Owen Taylor. It was modified by Philippe Lavoie &lt;philosophil [at] users.sourceforge.net&gt;.</p>

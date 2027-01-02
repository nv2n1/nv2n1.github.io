---
title: "xosd-config(1)"
name: "xosd-config"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xosd-config/"
description: "xosd-config – script to get information about the installed version of libxosd"
---

<p>xosd-config – script to get information about the installed version of libxosd</p> <h2>SYNOPSIS</h2>
<pre><code>xosd-config [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--libs] [--cflags]</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd-config</b> is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use <i>libxosd</i>. It is also used internally to the .m4 macros for GNU autoconf that are included with <i>libxosd</i>.</p> <h2>OPTIONS</h2>
<p><b>xosd-config</b> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>libxosd</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>libxosd</i> program.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>libxosd</i> program.</dd> 
<dt><b>--prefix</b><i>=PREFIX</i></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that <i>libxosd</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd> 
<dt><b>--exec-prefix=</b><i>PREFIX</i></dt> 
<dd>If specified, use PREFIX instead of the installation exec prefix that <i>libxosd</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 1998 Owen Taylor</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>
<p>This manual page was adapted by Philipp Hahn &lt;pmhahn@titan.lahn.de&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

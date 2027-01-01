---
title: "aalib-config(1)"
name: "aalib-config"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aalib-config/"
description: "aalib-config – script to get information about the installed version of aalib"
---

<p>aalib-config – script to get information about the installed version of aalib</p> <h2>SYNOPSIS</h2>
<pre><code>aalib-config [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--libs] [--static-libs] [--cflags]</code></pre><h2>DESCRIPTION</h2>
<p><i>aalib-config</i> is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use <i>aalib</i>. It is also used internally to the .m4 macros for GNU autoconf that are included with <i>aalib</i>.</p> <h2>OPTIONS</h2>
<p><i>aalib-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>aalib</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>aalib</i> program.</dd> 
<dt><b>--static-libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>aalib</i> program statically.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>aalib</i> program.</dd> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that <i>aalib</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd> 
<dt><b>--exec-prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation exec prefix that <i>aalib</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 1998 Owen Taylor</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>
<p>Modified for aalib by Joey Hess</p>

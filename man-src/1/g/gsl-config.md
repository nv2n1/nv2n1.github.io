---

title: "gsl-config(1)"
name: "gsl-config"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gsl-config/"
description: "gsl-config – script to get version number and compiler flags of the installed GSL library"
---

<p>gsl-config – script to get version number and compiler flags of the installed GSL library</p> <h2>SYNOPSIS</h2>
<pre><code>gsl-config [--prefix] [--version] [--libs]
    [--libs-without-cblas] [--cflags]</code></pre><h2>DESCRIPTION</h2>
<p><i>gsl-config</i> is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use <i>GSL</i>. It is also used internally to the .m4 macros for GNU autoconf that are included with <i>GSL</i>.</p> <h2>OPTIONS</h2>
<p><i>gsl-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>GSL</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>GSL</i> program, with cblas</dd> 
<dt><b>--libs-without-cblas</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>GSL</i> program, without cblas</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>GSL</i> program.</dd> 
<dt><b>--prefix</b></dt> 
<dd>Show the GSL installation prefix.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gtk-config/">gtk-config</a></b>(1), <b>gnome-config</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001 Christopher R. Gabriel</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>

---
title: "lib3ds-config(1)"
name: "lib3ds-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lib3ds-config/"
description: "lib3ds-config – script to get information about the installed version of lib3ds"
---

<p>lib3ds-config – script to get information about the installed version of lib3ds</p> <h2>SYNOPSIS</h2>
<pre><code>lib3ds-config [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--libs] [--cflags]</code></pre><h2>DESCRIPTION</h2>
<p><i>lib3ds-config</i> is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use <i>lib3ds</i>. It is also used internally to the .m4 macros for GNU autoconf that are included with <i>lib3ds</i>.</p> <h2>OPTIONS</h2>
<p><i>lib3ds-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>lib3ds</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>lib3ds</i> program.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>lib3ds</i> program.</dd> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that <i>lib3ds</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd> 
<dt><b>--exec-prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation exec prefix that <i>lib3ds</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU Lesser General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>This manpage is an almost word-for-word copy of the gtk-config manpage, written by Owen Taylor. It was modified by Marcelo E. Magallon &lt;mmagallo@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>

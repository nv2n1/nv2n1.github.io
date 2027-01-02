---
title: "libmcrypt-config(1)"
name: "libmcrypt-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libmcrypt-config/"
description: "libmcrypt-config – script to get information about the installed version of LIBMCRYPT."
---

<p>libmcrypt-config – script to get information about the installed version of LIBMCRYPT.</p> <h2>SYNOPSIS</h2>
<pre><code>libmcrypt-config [ --prefix[=DIR] ] [ --exec-prefix[=DIR] ] [ --libs ] [ --cflags ] [ --version ]</code></pre><h2>DESCRIPTION</h2>
<p><b>libmcrypt-config</b> is a tool that is used to determine the compiler and linker flags that should be used to compile and link programs that use <i>LIBMCRYPT</i> library.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use <i>PREFIX</i> instead of the installation prefix that <i>LIBMCRYPT</i> was built with when computing the output for the <b>--cflags</b> and <b>--libs</b> options. This option is also used for the exec prefix if <b>--exec-prefix</b> was not specified. This option must be specified before any <b>--libs</b> or <b>--cflags</b> options.</dd> 
<dt><b>--exec-prefix=PREFIX</b></dt> 
<dd>If specified, use <i>PREFIX</i> instead of the installation exec prefix that <i>LIBMCRYPT</i> was built with when computing the output for the <b>--cflags</b> and <b>--libs</b> options. This option must be specified before any <b>--libs</b> or <b>--cflags</b> options.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>LIBMCRYPT</i> program.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>LIBMCRYPT</i> program.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>LIBMCRYPT</i> on the standard output.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Christian Marillat &lt;marillat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others). Modified by RISKO Gergely &lt;risko@debian.org&gt; for libmcrpyt.</p>

---
title: "caca-config(1)"
name: "caca-config"
section: "1"
letter: "c"
url: "/docs/linux/man/1-caca-config/"
description: "caca-config – script to get information about the installed version of libcaca"
---

<p>caca-config – script to get information about the installed version of libcaca</p> <h2>SYNOPSIS</h2>
<pre><code>caca-config [ --prefix= DIR] [ --exec-prefix= DIR] [ --version ] [ --libs ] [ --cflags ]</code></pre><h2>DESCRIPTION</h2>
<p><b>caca-config</b> is a tool that is used to configure and determine the compiler and linker flags that should be used to compile and link progams, libraries, and plugins that use libcaca.</p>
<p>The use of <b>caca-config</b> is deprecated. The more generic tool <b>pkg-config</b> should be used instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a program or library that uses libcaca.</dd> 
<dt><b>--exec-prefix=</b><i>DIR</i></dt> 
<dd>If specified, use <i>DIR</i> instead of the installation exec prefix that libcaca was build with when computing the output for the --cflags and --libs options. This option must be specified before any of the --cflags and --libs options.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a program or library that uses libcaca.</dd> 
<dt><b>--prefix=</b><i>DIR</i></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that libcaca was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any of the --cflags and --libs options.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the currently installed version of libcaca on standard output.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gcc -o main.o $(caca-config --cflags) -c main.c</dt> 
<dd>is how you might use <b>caca-config</b> to compile a C source file for an executable program.</dd> 
<dt>gcc -o my_app $(caca-config --libs) main.o util.o</dt> 
<dd>is how you might use <b>caca-config</b> to link compiled objects into an executable program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1)</p> <h2>AUTHOR</h2>
<p>The libcaca library was written by Sam Hocevar &lt;sam@hocevar.net&gt;.</p>
<p>This manual page was written for sdl-config by Branden Robinson, originally for Progeny Linux Systems, Inc., and the Debian Project. It was adapted to libcaca by Sam Hocevar.</p>

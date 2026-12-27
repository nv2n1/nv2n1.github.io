---
title: "sdl2-config(1)"
name: "sdl2-config"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdl2-config/"
description: "sdl2-config – script to get information about the installed version of SDL"
---

<p>sdl2-config – script to get information about the installed version of SDL</p> <h2>SYNOPSIS</h2>
<pre><code>sdl2-config [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--cflags] [--libs] [--static-libs]</code></pre><h2>DESCRIPTION</h2>
<p><b>sdl2-config</b> is a tool that is used to configure and determine the compiler and linker flags that should be used to compile and link programs, libraries, and plugins that use SDL. It is also used internally by the m4 macros that are included with SDL.</p>
<p>In new code, consider using <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) or <b>pkgconf</b>(1) instead of <b>sdl2-config.</b> To support cross-compiling, if the environment variable <b>PKG_CONFIG</b> is set, its value should be used instead of the literal name <b>pkg-config</b> or <b>pkgconf</b>.</p>
<p>In Autotools build systems, the preferred way to detect SDL is with the <b>PKG_CHECK_MODULES([SDL], [sdl2])</b> macro invocation from <b>pkg.m4</b>(7).</p>
<p>In Meson build systems, the preferred way to detect SDL is with Meson's usual <b>dependency('sdl2')</b> function call.</p>
<p>In CMake build systems, the preferred way to detect SDL is to use <b>find_package(SDL2 CONFIG)</b> and optionally <b>find_package(SDL2 CONFIG COMPONENTS SDL2main)</b>, then link to <b>SDL2::SDL2</b> and optionally <b>SDL2::SDL2main</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a program or library that uses SDL.</dd>
<dd>The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config} --cflags sdl2</b>.</dd></dl>
<dl> 
<dt><b>--exec-prefix[=<i>DIR</i>]</b></dt> 
<dd>If <i>DIR</i> is not specified, print the exec prefix of the current SDL installation. The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config} --variable=exec_prefix sdl2</b>.</dd>
<dd>If <i>DIR</i> is specified, use it instead of the installation exec prefix that SDL was built with when computing the output for the --cflags, --libs and --static-libs options. This option must be specified before any of the options --cflags, --libs and --static-libs. The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config}</b> <b>--define-variable=exec_prefix=</b><i>DIR</i> <b></b>[<b>--cflags</b>|<b>--libs</b>|...] <b>sdl2</b>.</dd></dl>
<dl> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a program that uses SDL.</dd>
<dd>The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config} --libs sdl2</b>.</dd></dl>
<dl> 
<dt><b>--static-libs</b></dt> 
<dd>Print the linker flags that are necessary to statically link a program that uses SDL.</dd>
<dd>The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config} --static --libs sdl2</b>.</dd></dl>
<dl> 
<dt><b>--prefix[=<i>DIR</i>]</b></dt> 
<dd>If <i>DIR</i> is not specified, print the prefix of the current SDL installation. The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config} --variable=prefix sdl2</b>.</dd>
<dd>If <i>DIR</i> is specified, use it instead of the installation prefix that SDL was built with when computing the output for the --cflags, --libs and --static-libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any of the options --cflags, --libs and --static-libs. The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config}</b> <b>--define-variable=prefix=</b><i>DIR</i> <b></b>[<b>--cflags</b>|<b>--libs</b>|...] <b>sdl2</b>.</dd></dl>
<dl> 
<dt><b>--version</b></dt> 
<dd>Prints the currently installed version of SDL on standard output. The pkg-config equivalent is <b>${PKG_CONFIG:-pkg-config} --modversion</b> <b>sdl2</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gcc -o main.o $(sdl2-config --cflags) main.c</dt> 
<dd>is how you might use <b>sdl2-config</b> to compile a C source file for an executable program.</dd> 
<dt>gcc -o my_app $(sdl2-config --libs) main.o util.o</dt> 
<dd>is how you might use <b>sdl2-config</b> to link compiled objects into an executable program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pkgconf</b>(1), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1), <b>pc</b>(5), <b>pkg.m4</b>(7)</p> <h2>AUTHOR</h2>
<p>The Simple DirectMedia Layer (SDL) library was written by Sam Lantinga.</p>
<p>This manual page was written by Branden Robinson, originally for Progeny Linux Systems, Inc., and the Debian Project. <br/> Updated in 2013 by Manuel A. Fernandez Montecelo &lt;mafm@debian.org&gt;. <br/> Updated in 2024 by Simon McVittie.</p>

---
title: "allegro-config(1)"
name: "allegro-config"
section: "1"
letter: "a"
url: "/docs/linux/man/1-allegro-config/"
description: "allegro-config – script to get information about the installed version of Allegro"
---

<p>allegro-config – script to get information about the installed version of Allegro</p> <h2>SYNOPSIS</h2>
<pre><code>allegro-config [--prefix[=DIR]] [--exec-prefix[=DIR]] [--version] [--libs] [--cflags] [--static] [--shared] [--env] [release|debug|profile]</code></pre><h2>DESCRIPTION</h2>
<p><i>allegro-config</i> is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use the <i>Allegro</i> library. It is intended to be used on Unix systems instead of the simple &quot;-lalleg&quot; call.</p> <h2>EXAMPLE</h2>
<p><i>gcc -o mygame mygame.o `allegro-config --libs`</i></p>
<p><i>allegro-config</i> will insert arguments needed to link into the command line.</p> <h2>OPTIONS</h2>
<p><i>allegro-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>Allegro</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link an <i>Allegro</i> program.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile an <i>Allegro</i> program.</dd> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that <i>Allegro</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd> 
<dt><b>--exec-prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation exec prefix that <i>Allegro</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd> 
<dt><b>--static</b></dt> 
<dd>Like --libs, but always print the linker flags needed to get a statically linked executable.</dd> 
<dt><b>--shared</b></dt> 
<dd>Like --libs, but always print the linker flags needed to get an executable linked against shared libs.</dd> 
<dt><b>--env</b></dt> 
<dd>Print some needed environment variables in the way needed in shell scripts. Output may be loaded into your environment using <p>BASH#&gt; eval `allegro-config --env`</p> </dd> 
<dt><b>release</b></dt> 
<dd>This will use the optimized Allegro library which you should use when you are compiling for a release.</dd> 
<dt><b>debug</b></dt> 
<dd>This will add extra debug info into your programs, useful to find out where your program crashed or simply to debug it (names of functions are seen). You may choose this option while developing a program.</dd> 
<dt><b>profile</b></dt> 
<dd>This may be used when you want to profile your program - i.e. measure the speeds of various function calls.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>allegro-dev-tools</b>(1) <br/> The <b>allegro</b> info entry</p> <h2>COPYRIGHT</h2>
<p>This manual page was written by Eduard Bloch &lt;blade@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It is heavily based on a similar manpage for gtk-config, written by Owen Taylor. His notice:</p>
<p>Copyright © 1998 Owen Taylor</p>
<p>Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.</p>

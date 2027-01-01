---
title: "afterimage-config(1)"
name: "afterimage-config"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afterimage-config/"
description: "afterimage-config – script to get information about the installed version of libAfterImage"
---

<p>afterimage-config – script to get information about the installed version of libAfterImage</p> <h2>SYNOPSIS</h2>
<pre><code>afterimage-config [--prefix[=PREFIX]] [--exec-prefix[=PREFIX]] [--version] [--libs [--external-only]] [--libtool] [--cflags] [--have-afterbase] [--preferred-image-format] [--have-x-support] [LIBRARIES]</code></pre><h2>DESCRIPTION</h2>
<p><i>afterimage-config</i> is a tool that is used to configure to determine the compiler and linker flags that should be used to compile and link programs that use <i>libAfterImage</i> library.</p> <h2>OPTIONS</h2>
<p><i>afterimage-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>libAfterImage</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a program using <i>libAfterImage</i>.</dd> 
<dt><b>--libs --external-only</b></dt> 
<dd>Print the linker flags containing only external (i.e. not coming from afterstep package) libraries needed to link a program using <i>libAfterImage</i>.</dd> 
<dt><b>--libtool</b></dt> 
<dd>Print the name of file containing <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1) definitions.</dd> 
<dt><b>--have-afterbase</b></dt> 
<dd>Print `<i>yes</i>' if <i>libAfterBase</i> is available.</dd> 
<dt><b>--preferred-image-format</b></dt> 
<dd>Print the image format set as preferred when <i>libAfterImage</i> was compiled.</dd> 
<dt><b>--have-x-support</b></dt> 
<dd>Print `<i>yes</i>' if <b>X</b> support is available.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>libAfterImage</i> program.</dd> 
<dt><b>--prefix</b></dt> 
<dd>Print the prefix with which <i>libAfterImage</i> was compiled.</dd> 
<dt><b>--prefix=</b><i>PREFIX</i></dt> 
<dd>If specified, use <i>PREFIX</i> instead of the installation prefix that <i>libAfterImage</i> was built with when computing the output for the --cflags and --libs options. This option is also used for the exec prefix if --exec-prefix was not specified. This option must be specified before any --libs or --cflags options.</dd> 
<dt><b>--exec-prefix</b></dt> 
<dd>Print the exec-prefix with which <i>libAfterImage</i> was compiled.</dd> 
<dt><b>--exec-prefix=</b><i>PREFIX</i></dt> 
<dd>If specified, use <i>PREFIX</i> instead of the installation exec prefix that <i>libAfterImage</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd>
</dl> <h2>COPYRIGHT</h2>
<p><i>libAfterBase</i></p>
<pre>        Copyright © 1999-2004 Sasha Vasko     &lt;sasha at aftercode.net&gt;
        Copyright © 2000,2001 Andrew Ferguson &lt;andrew@owsla.cjb.net&gt;
        Copyright © 1999 Ethan Fischer        &lt;allanon@crystaltokyo.com&gt;
        Copyright © 1998 Pierre Clerissi      &lt;clerissi@pratique.fr&gt;</pre>
<p><i>libAfterImage</i></p>
<pre>        Copyright © 1999-2004 Sasha Vasko &lt;sasha at aftercode.net&gt;
        Copyright © 2004 Valeriy Onuchin &lt;Valeri dot Onoutchine at cern dot ch&gt;
        Copyright © 2001 Eric Kowalski &lt;eric@beancrock.net&gt;
        Copyright © 1999,2001 Ethan Fisher &lt;allanon@crystaltokyo.com&gt;
        Copyright © 1999-2001 Free Software Foundation, Inc.
        Copyright © 2004 Maxim Nikulin &lt;nikulin at gorodok.net&gt; </pre>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Robert Luberda &lt;robert@debian.org&gt;, strongly based on the cppunit-config man page, which itself is an almost word-for-word copy of the gtk-config manpage, written by Owen Taylor. The cppunit-config man page was modified by E. Sommerlade &lt;eric@sommerla.de&gt;.</p>

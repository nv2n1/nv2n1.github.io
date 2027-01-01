---
title: "afterimage-libs(1)"
name: "afterimage-libs"
section: "1"
letter: "a"
url: "/docs/linux/man/1-afterimage-libs/"
description: "afterimage-libs – script to get information about the installed version of libAfterImage"
---

<p>afterimage-libs – script to get information about the installed version of libAfterImage</p> <h2>SYNOPSIS</h2>
<pre><code>afterimage-libs [--external-only] [--have-afterbase] [--preferred-image-format]</code></pre><h2>DESCRIPTION</h2>
<p><i>afterimage-libs</i> is a tool that is used to configure to determine the linker flags that should be used to link programs that use <i>libAfterImage</i> library.</p>
<p>When called without any options, prints the linker flags that are necessary to link a program using <i>libAfterImage</i>.</p> <h2>OPTIONS</h2>
<p><i>afterimage-libs</i> accepts the following options:</p>
<dl> 
<dt><b>--external-only</b></dt> 
<dd>Print the linker flags containing only external (i.e. not coming from afterstep package) libraries needed to link a program using <i>libAfterImage</i>.</dd> 
<dt><b>--have-afterbase</b></dt> 
<dd>Print `<i>yes</i>' if <i>libAfterBase</i> is available.</dd> 
<dt><b>--preferred-image-format</b></dt> 
<dd>Print the image format set as preferred when <i>libAfterImage</i> was compiled.</dd>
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
<p>This manual page was written by Robert Luberda &lt;robert@debian.org&gt;, strongly based on the cppunit-libs man page, which itself is an almost word-for-word copy of the gtk-libs manpage, written by Owen Taylor. The cppunit-libs man page was modified by E. Sommerlade &lt;eric@sommerla.de&gt;.</p>

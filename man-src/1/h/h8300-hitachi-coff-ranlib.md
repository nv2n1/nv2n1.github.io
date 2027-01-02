---
title: "h8300-hitachi-coff-ranlib(1)"
name: "h8300-hitachi-coff-ranlib"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h8300-hitachi-coff-ranlib/"
description: "ranlib – generate index to archive."
---

<p>ranlib – generate index to archive.</p> <h2>SYNOPSIS</h2>
<pre><code>ranlib [-vV] archive</code></pre><h2>DESCRIPTION</h2>
<p><b>ranlib</b> generates an index to the contents of an archive and stores it in the archive. The index lists each symbol defined by a member of an archive that is a relocatable object file.</p>
<p>You may use <b>nm -s</b> or <b>nm --print-armap</b> to list this index.</p>
<p>An archive with such an index speeds up linking to the library and allows routines in the library to call each other without regard to their placement in the archive.</p>
<p>The GNU <b>ranlib</b> program is another form of GNU <b>ar</b>; running <b>ranlib</b> is completely equivalent to executing <b>ar -s</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Show the version number of <b>ranlib</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ar/">ar</a></i>(1), <i><a href="/docs/linux/man/1-nm/">nm</a></i>(1), and the Info entries for <i>binutils</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled ``GNU Free Documentation License''.</p>

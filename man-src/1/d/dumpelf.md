---
title: "dumpelf(1)"
name: "dumpelf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumpelf/"
description: "dumpelf – dump internal ELF structure"
---

<p>dumpelf – dump internal ELF structure</p> <h2>SYNOPSIS</h2>
<pre><code>dumpelf [options] ELFs</code></pre><h2>DESCRIPTION</h2>
<p><b>dumpelf</b> is a user-space utility to dump all of the internal ELF structures into the equivalent C structures for fun debugging and/or reference purposes.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Show condensed usage and exit</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print version and exit</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose (can be used more than once)</p> <h2>HOMEPAGE</h2>
<p><b>https://wiki.gentoo.org/wiki/Hardened/PaX_Utilities</b></p> <h2>REPORTING BUGS</h2>
<p>Please include as much information as possible (using any available debugging options) and send bug reports to the maintainers (see the <b>AUTHORS</b> section). Please use the Gentoo bugzilla at <b>https://bugs.gentoo.org/</b> if possible.</p> <h2>SEE ALSO</h2>
<p><b>chpax</b>(1), <b>dumpelf</b>(1), <b>paxctl</b>(1), <b>pspax</b>(1), <b><a href="/docs/linux/man/1-readelf/">readelf</a></b>(1), <b>scanelf</b>(1), <b><a href="/docs/linux/man/5-elf/">elf</a></b>(5)</p> <h2>AUTHORS</h2>
<p><b>Ned Ludd</b> &lt;solar@gentoo.org&gt;</p>
<p>Maintainer</p>
<p><b>Mike Frysinger</b> &lt;vapier@gentoo.org&gt;</p>
<p>Maintainer</p>
<p><b>Fabian Groffen</b> &lt;grobian@gentoo.org&gt;</p>
<p>Mach-O Maintainer</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>https://wiki.gentoo.org/wiki/Hardened/PaX_Utilities</dd> 
<dt> 2.</dt> 
<dd>https://bugs.gentoo.org/</dd>
</dl>

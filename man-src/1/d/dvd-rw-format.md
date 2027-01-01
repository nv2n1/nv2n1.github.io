---
title: "dvd+rw-format(1)"
name: "dvd-rw-format"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvd-rw-format/"
description: "dvd+rw-format – format DVD+-RW/-RAM disk"
---

<p>dvd+rw-format – format DVD+-RW/-RAM disk</p>
 <h2>SYNOPSIS</h2>
<pre><code>dvd+rw-format [-force[=full]] [-lead-out | -blank[=full]] [-ssa[=none | default | max]] /dev/dvd</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dvd+rw-format</b> command formats dvd disk in the specified dvd drive (e.g. <i>/dev/dvd</i>).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-force[=full]</b></dt> 
<dd>This forces to format dvd as new while wiping any existing data.</dd> 
<dt><b>-blank[=full]</b></dt> 
<dd>This blanks dvd while changing to sequential mode.</dd> 
<dt><b>-lead-out</b></dt> 
<dd>This relocates the lead-out next to outermost written sector as well as makes sure there is no virgin surface before it. Previously written data is not affected by this operation. Useful for addressing <b>DVD-ROM compatibility,</b> or playability of already recorded media in legacy units.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Most up-to-date information on dvd+rw-tools is available at http://fy.chalmers.se/~appro/linux/DVD+RW/.</p>
<p>The manpage for <b>genisofs</b>(8), <b><a href="/docs/linux/man/1-growisofs/">growisofs</a></b>(1), <b>dvd+rw-mediainfo</b>(1), <b>dvd+rw-booktype</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>dvd+rw-format</b> was written by Andy Polyakov &lt;appro@fy.chalmers.se&gt;. This manual page was written by Osamu Aoki &lt;osamu@debian.org&gt; for the Debian project.</p>

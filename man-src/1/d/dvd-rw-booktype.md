---
title: "dvd+rw-booktype(1)"
name: "dvd-rw-booktype"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvd-rw-booktype/"
description: "dvd+rw-booktype – format DVD+-RW/-RAM disk with a logical format"
---

<p>dvd+rw-booktype – format DVD+-RW/-RAM disk with a logical format</p>
 <h2>SYNOPSIS</h2>
<pre><code>dvd+rw-booktype [-dvd-rom-spec | -dvd+rw-spec | -dvd+r-spec | -inq] [ -media | -unit| -unit+rw | -unit+r] /dev/dvd</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dvd+rw-booktype</b> command formats dvd disk in the specified dvd drive (e.g. <i>/dev/dvd</i>) with a specified logical format. <b>You can't expect this utility to work with all recorders.</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-dvd-rom</b></dt> 
<dd>This is useful for addressing <b>DVD-ROM compatibility,</b> or playability in legacy units.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Most up-to-date information on dvd+rw-tools is available at http://fy.chalmers.se/~appro/linux/DVD+RW/.</p>
<p>The manpage for <b>genisoimage</b>(8), <b><a href="/docs/linux/man/1-growisofs/">growisofs</a></b>(1), <b>dvd+rw-mediainfo</b>(1), <b>dvd+rw-format</b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>dvd+rw-booktype</b> was written by Andy Polyakov &lt;appro@fy.chalmers.se&gt;. This manual page was written by Osamu Aoki &lt;osamu@debian.org&gt; for the Debian project.</p>

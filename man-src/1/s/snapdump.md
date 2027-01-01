---
title: "snapdump(1)"
name: "snapdump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snapdump/"
description: "snapdump – List contents of Sinclair ZX Spectrum snapshot files"
---

<p>snapdump – List contents of Sinclair ZX Spectrum snapshot files</p> <h2>SYNOPSIS</h2>
<pre><code>snapdump [ -m ] infile</code></pre><h2>DESCRIPTION</h2>
<p>snapdump describes the machine status and the attached peripherals stored in a snapshot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-m</i></dt> 
<dd>Dump ROM/RAM/Flash memory pages to separate files.</dd> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>give brief usage help, listing available options.</dd> 
<dt><i>-V</i>, <i>--version</i></dt> 
<dd>output version information.</dd> 
<dt><i>infile</i></dt> 
<dd>specifies the snapshot to be described. This file can be in any of the snapshot formats supported by <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3).</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-fuse/">fuse</a></i>(1), <i><a href="/docs/linux/man/1-fuse-utils/">fuse-utils</a></i>(1), <i><a href="/docs/linux/man/3-libspectrum/">libspectrum</a></i>(3)</p> <h2>AUTHOR</h2>
<p>Sergio Baldoví (serbalgi@gmail.com).</p>

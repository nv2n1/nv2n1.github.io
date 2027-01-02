---
title: "apfs-snap(8)"
name: "apfs-snap"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apfs-snap/"
description: "apfs-snap – take an snapshot of an APFS filesystem"
---

<p>apfs-snap – take an snapshot of an APFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>apfs-snap mountpoint name</code></pre><h2>DESCRIPTION</h2>
<p><b>apfs-snap</b> is an experimental tool that takes a snapshot of the APFS filesystem mounted on the given <i>mountpoint</i>. The label for the new snapshot must be specified in <i>name</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print the version number of <b>apfs-snap</b> and exit.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please report bugs via email or, if preferred, file a github issue at https://github.com/eafer/apfsprogs/issues.</p> <h2>AUTHOR</h2>
<p>Written by Ernesto A. Fernández &lt;ernesto@corellium.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>apfsck</b>(8), <b>mkapfs</b>(8)</p>

---
title: "btrfs-map-logical(8)"
name: "btrfs-map-logical"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-map-logical/"
description: "btrfs-map-logical – map btrfs logical extent to physical extent"
---

<p>btrfs-map-logical – map btrfs logical extent to physical extent</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs-map-logical &lt;options&gt; &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs-map-logical</b> can be used to find out what the physical offsets are on the mirrors, the result is dumped to stdout by default.</p>
<p>Mainly used for debug purpose.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-l|--logical &lt;logical_num&gt;</b></dt> 
<dd>Logical extent to map.</dd> 
<dt><b>-c|--copy &lt;copy&gt;</b></dt> 
<dd>Copy of the extent to read(usually 1 or 2).</dd> 
<dt><b>-o|--output &lt;filename&gt;</b></dt> 
<dd>Output file to hold the extent.</dd> 
<dt><b>-b|--bytes &lt;bytes&gt;</b></dt> 
<dd>Number of bytes to read.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>btrfs-map-logical</b> will return 0 if no error happened. If any problems happened, 1 will be returned.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>

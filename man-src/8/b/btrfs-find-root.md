---
title: "btrfs-find-root(8)"
name: "btrfs-find-root"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-find-root/"
description: "btrfs-find-root – filter to find btrfs root"
---

<p>btrfs-find-root – filter to find btrfs root</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs-find-root [options] &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs-find-root</b> is used to find the satisfied root, you can filter by root tree's objectid, generation, level.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a</b></dt> 
<dd>Search through all metadata extents, even the root has been already found.</dd> 
<dt><b>-g</b><i> &lt;generation&gt;</i></dt> 
<dd>Filter root tree by it's original transaction id, tree root's generation in default.</dd> 
<dt><b>-o</b><i> &lt;objectid&gt;</i></dt> 
<dd>Filter root tree by it's objectid,tree root's objectid in default.</dd> 
<dt><b>-l</b><i> &lt;level&gt;</i></dt> 
<dd>Filter root tree by b-tree's level, level 0 in default.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>btrfs-find-root</b> will return 0 if no error happened. If any problems happened, 1 will be returned.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>

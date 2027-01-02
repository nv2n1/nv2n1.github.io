---
title: "btrfs-orphan-cleaner-progress(1)"
name: "btrfs-orphan-cleaner-progress"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btrfs-orphan-cleaner-progress/"
description: "btrfs-orphan-cleaner-progress – show progress information about background deletion of btrfs subvolumes"
---

<p>btrfs-orphan-cleaner-progress – show progress information about background deletion of btrfs subvolumes</p>
 <h2>SYNOPSIS</h2>
<pre><code>btrfs-orphan-cleaner-progress [args] mountpoint</code></pre><h2>DESCRIPTION</h2>
<p>The <b>btrfs-orphan-cleaner-progress</b> program shows live progress of the deletion of subvolumes that is happening in the background.</p>
<p>Ever deleted too many subvolumes at the same time, resulting in having a kernel thread &quot;btrfs-cleaner&quot; go wild using cpu or writing to disk? There's no way to stop this process any more, but at least we can get a good idea what progress it is making.</p>
<p>Because the needed information is retrieved using the btrfs kernel API, it has to be run as root.</p>
<p><b>btrfs-orphan-cleaner-progress</b> shows the amount of orphaned subvolumes that are waiting to be removed. If current one that is being processed takes more than a fraction of time, progress will be reported with 2 minute intervals.</p>
<p>Example output:</p>
<p> <br/> 100 orphans left to clean <br/> dropping root 1294230 for at least 0 sec drop_progress (637928 EXTENT_DATA 0) <br/> dropping root 1294230 finished after at least 109 sec <br/> 99 orphans left to clean <br/> dropping root 1094252 for at least 0 sec drop_progress (5504 DIR_ITEM 1048466060) <br/> dropping root 1094252 for at least 120 sec drop_progress (1058244 INODE_REF 1056848) <br/> dropping root 1094252 finished after at least 121 sec <br/> 98 orphans left to clean <br/> dropping root 1299468 for at least 0 sec drop_progress (14216 DIR_INDEX 33) <br/> dropping root 1299468 finished after at least 17 sec <br/> 97 orphans left to clean <br/> dropping root 1294116 for at least 0 sec drop_progress (4297 INODE_ITEM 0) <br/> dropping root 1294116 finished after at least 6 sec <br/> 96 orphans left to clean <br/> dropping root 1094148 for at least 0 sec drop_progress (3193 INODE_REF 1558) <br/> dropping root 1094148 finished after at least 7 sec <br/> 95 orphans left to clean <br/> dropping root 1294233 for at least 0 sec drop_progress (29155 INODE_REF 28406) <br/> dropping root 1294233 for at least 120 sec drop_progress (1718475 INODE_ITEM 0) <br/> dropping root 1294233 for at least 240 sec drop_progress (2930889 DIR_INDEX 17) <br/> dropping root 1294233 for at least 360 sec drop_progress (3739430 INODE_ITEM 0) <br/> dropping root 1294233 for at least 480 sec drop_progress (5077225 INODE_ITEM 0) <br/> dropping root 1294233 for at least 600 sec drop_progress (5762256 EXTENT_DATA 0) <br/> dropping root 1294233 for at least 720 sec drop_progress (6754272 INODE_REF 6754207) <br/> dropping root 1294233 for at least 840 sec drop_progress (7279795 INODE_ITEM 0) <br/> dropping root 1294233 for at least 960 sec drop_progress (7969363 DIR_ITEM 985984353) <br/> dropping root 1294233 for at least 1080 sec drop_progress (8304717 DIR_INDEX 25) <br/> dropping root 1294233 for at least 1200 sec drop_progress (8668644 EXTENT_DATA 0) <br/> dropping root 1294233 finished after at least 1292 sec <br/> 94 orphans left to clean <br/> dropping root 1094253 for at least 0 sec drop_progress (15681 DIR_ITEM 1073933304) <br/> dropping root 1094253 for at least 120 sec drop_progress (937036 INODE_REF 936022) <br/> [...] <br/> 73 orphans left to clean <br/> dropping root 1094244 for at least 0 sec drop_progress (183679 INODE_ITEM 0) <br/> dropping root 1094244 finished after at least 6 sec <br/> 72 orphans left to clean <br/> 69 orphans left to clean <br/> dropping root 1094183 for at least 0 sec drop_progress (112400 DIR_ITEM 4071209755) <br/> dropping root 1094183 finished after at least 6 sec <br/> 68 orphans left to clean <br/> 66 orphans left to clean <br/> dropping root 1094184 for at least 0 sec drop_progress (265876 DIR_ITEM 2364958367) <br/> dropping root 1094184 finished after at least 7 sec <br/> 65 orphans left to clean <br/> dropping root 1299429 for at least 0 sec drop_progress (69781 INODE_ITEM 0) <br/> dropping root 1299429 finished after at least 6 sec <br/> 64 orphans left to clean <br/> 63 orphans left to clean <br/> 62 orphans left to clean <br/> [...]</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the built-in help message and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>This program is an example of what can be done using the python-btrfs library.</p>
<p>Source and documentation on github: https://github.com/knorrie/python-btrfs</p>

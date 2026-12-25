---
title: "btrfs-select-super(8)"
name: "btrfs-select-super"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-select-super/"
description: "btrfs-select-super – overwrite primary superblock with a backup copy"
---

<p>btrfs-select-super – overwrite primary superblock with a backup copy</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs-select-super -s number &lt;device&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Destructively overwrite all copies of the superblock with a specified copy. This helps in certain cases, for example when write barriers were disabled during a power failure and not all superblocks were written, or if the primary superblock is damaged, e.g. accidentally overwritten.</p>
<p>The filesystem specified by <i>device</i> must not be mounted.</p>
<p><b>Note:</b></p> <p>Prior to overwriting the primary superblock, please make sure that the backup copies are valid!</p><p>To dump a superblock use the <b>btrfs inspect-internal dump-super</b> command.</p>
<p>Then run the check (in the non-repair mode) using the command <b>btrfs check -s</b> where <i>-s</i> specifies the superblock copy to use.</p>
<p>Superblock copies exist in the following offsets on the device:</p> <ul> <li>primary: 64KiB (65536)</li> <li>1st copy: 64MiB (67108864)</li> <li>2nd copy: 256GiB (274877906944)</li>
</ul><p>A superblock size is 4KiB (4096).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-s|--super &lt;N&gt;</b></dt> 
<dd>use Nth superblock copy, valid values are 0 1 or 2 if the respective superblock offset is within the device size</dd>
</dl><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs/">btrfs</a>(8) &lt;&gt;</p>

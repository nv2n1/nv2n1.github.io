---
title: "probe::ioblock_trace.bounce(3)"
name: "probe-ioblock_trace-bounce"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-ioblock_trace-bounce/"
description: "probe::ioblock_trace.bounce – Fires whenever a buffer bounce is needed for at least one page of a block IO request."
---

<p>probe::ioblock_trace.bounce – Fires whenever a buffer bounce is needed for at least one page of a block IO request.</p> <h2>SYNOPSIS</h2>
<pre><code>ioblock_trace.bounce </code></pre><h2>VALUES</h2>
<p><i>bdev</i></p>
<p>target block device</p>
<p><i>ino</i></p>
<p>i-node number of the mapped file</p>
<p><i>vcnt</i></p>
<p>bio vector count which represents number of array element (page, offset, length) which makes up this I/O request</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>opf</i></p>
<p>operations and flags</p>
<p><i>sector</i></p>
<p>beginning sector for the entire bio</p>
<p><i>devname</i></p>
<p>device for which a buffer bounce was needed.</p>
<p><i>q</i></p>
<p>request queue on which this bio was queued.</p>
<p><i>bdev_contains</i></p>
<p>points to the device object which contains the partition (when bio structure represents a partition)</p>
<p><i>flags</i></p>
<p>see below BIO_UPTODATE 0 ok after I/O completion BIO_RW_BLOCK 1 RW_AHEAD set, and read/write would block BIO_EOF 2 out-out-bounds error BIO_SEG_VALID 3 nr_hw_seg valid BIO_CLONED 4 doesn't own data BIO_BOUNCED 5 bio is a bounce bio BIO_USER_MAPPED 6 contains user pages BIO_EOPNOTSUPP 7 not supported</p>
<p><i>idx</i></p>
<p>offset into the bio vector array <i>phys_segments</i> - number of segments in this bio after physical address coalescing is performed.</p>
<p><i>bytes_done</i></p>
<p>number of bytes transferred</p>
<p><i>rw</i></p>
<p>binary trace for read/write request</p>
<p><i>p_start_sect</i></p>
<p>points to the start sector of the partition structure of the device</p>
<p><i>size</i></p>
<p>total size in bytes</p> <h2>CONTEXT</h2>
<p>The process creating a block IO request.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::ioblock</i>(3stap)</p>

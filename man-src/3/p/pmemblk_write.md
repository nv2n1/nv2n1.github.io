---
title: "pmemblk_write(3)"
name: "pmemblk_write"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemblk_write/"
description: "pmemblk_read()(DEPRECATED), pmemblk_write()(DEPRECATED) – read or write a block from a block memory pool"
---

<p><b>pmemblk_read</b>()(DEPRECATED), <b>pmemblk_write</b>()(DEPRECATED) - read or write a block from a block memory pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemblk.h&gt;
int pmemblk_read(PMEMblkpool *pbp, void *buf, long long blockno);
int pmemblk_write(PMEMblkpool *pbp, const void *buf, long long blockno);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemblk_read</b>() function reads the block with block number <i>blockno</i> from memory pool <i>pbp</i> into the buffer <i>buf</i>. Reading a block that has never been written by <b>pmemblk_write</b>() will return a block of zeroes.</p>
<p>The <b>pmemblk_write</b>() function writes a block from <i>buf</i> to block number <i>blockno</i> in the memory pool <i>pbp</i>. The write is atomic with respect to other reads and writes. In addition, the write cannot be torn by program failure or system crash; on recovery the block is guaranteed to contain either the old data or the new data, never a mixture of both.</p> <h2>RETURN VALUE</h2>
<p>On success, the <b>pmemblk_read</b>() and <b>pmemblk_write</b>() functions return 0. On error, they return -1 and set <i>errno</i> appropriately.</p> <h2>SEE ALSO</h2>
<p><b>libpmemblk</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>

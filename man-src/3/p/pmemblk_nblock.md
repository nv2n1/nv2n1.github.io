---
title: "pmemblk_nblock(3)"
name: "pmemblk_nblock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemblk_nblock/"
description: "pmemblk_bsize()(DEPRECATED), pmemblk_nblock()(DEPRECATED) – check number of available blocks or usable space in block memory pool"
---

<p><b>pmemblk_bsize</b>()(DEPRECATED), <b>pmemblk_nblock</b>()(DEPRECATED) - check number of available blocks or usable space in block memory pool</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemblk.h&gt;
size_t pmemblk_bsize(PMEMblkpool *pbp);
size_t pmemblk_nblock(PMEMblkpool *pbp);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemblk_bsize</b>() function returns the block size of the specified block memory pool, that is, the value which was passed as <i>bsize</i> to <b>pmemblk_create</b>(). <i>pbp</i> must be a block memory pool handle as returned by <b>pmemblk_open</b>(3) or <b>pmemblk_create</b>(3).</p>
<p>The <b>pmemblk_nblock</b>() function returns the usable space in the block memory pool. <i>pbp</i> must be a block memory pool handle as returned by <b>pmemblk_open</b>(3) or <b>pmemblk_create</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>pmemblk_bsize</b>() function returns the block size of the specified block memory pool.</p>
<p>The <b>pmemblk_nblock</b>() function returns the usable space in the block memory pool, expressed as the number of blocks available.</p> <h2>SEE ALSO</h2>
<p><b>pmemblk_create</b>(3), <b>pmemblk_open</b>(3), <b>libpmemblk</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>

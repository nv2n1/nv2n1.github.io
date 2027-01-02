---
title: "pmemblk_set_error(3)"
name: "pmemblk_set_error"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemblk_set_error/"
description: "pmemblk_set_zero()(DEPRECATED), pmemblk_set_error()(DEPRECATED) – block management functions"
---

<p><b>pmemblk_set_zero</b>()(DEPRECATED), <b>pmemblk_set_error</b>()(DEPRECATED) - block management functions</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemblk.h&gt;
int pmemblk_set_zero(PMEMblkpool *pbp, long long blockno);
int pmemblk_set_error(PMEMblkpool *pbp, long long blockno);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemblk_set_zero</b>() function writes zeros to block number <i>blockno</i> in persistent memory resident array of blocks <i>pbp</i>. Using this function is faster than actually writing a block of zeros since <b>libpmemblk</b>(7) uses metadata to indicate the block should read back as zero.</p>
<p>The <b>pmemblk_set_error</b>() function sets the error state for block number <i>blockno</i> in persistent memory resident array of blocks <i>pbp</i>. A block in the error state returns <i>errno</i> <b>EIO</b> when read. Writing the block clears the error state and returns the block to normal use.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>pmemblk_set_zero</b>() and <b>pmemblk_set_error</b>() return 0. On error, they return -1 and set <i>errno</i> appropriately.</p> <h2>SEE ALSO</h2>
<p><b>libpmemblk</b>(7) and <b>&lt;https://pmem.io&gt;</b></p>

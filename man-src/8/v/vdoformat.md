---
title: "vdoformat(8)"
name: "vdoformat"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdoformat/"
description: "vdoformat – format a VDO device"
---

<p>vdoformat – format a VDO device</p> <h2>SYNOPSIS</h2>
<pre><code>vdoformat [options...] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>vdoformat</b> formats the file named by <i>filename</i> as a VDO device. This is analogous to low-level device formatting. The device will not be formatted if it already contains a VDO, unless the --force flag is used.</p>
<p><b>vdoformat</b> can also modify some of the formatting parameters.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b></dt> 
<dd>Format the block device, even if there is already a VDO formatted thereupon.</dd> 
<dt><b>--help</b></dt> 
<dd>Print this help message and exit.</dd> 
<dt><b>--logical-size=<i>size</i></b></dt> 
<dd>Set the logical (provisioned) size of the VDO device to <i>size</i>. A size suffix of K for kilobytes, M for megabytes, G for gigabytes, T for terabytes, or P for petabytes is optional. The default unit is megabytes.</dd> 
<dt><b>--slab-bits=<i>bits</i></b></dt> 
<dd>Set the free space allocator's slab size to 2^<i>bits</i> 4 KB blocks. <i>bits</i> must be a value between 13 and 23 (inclusive), corresponding to a slab size between 32 MB and 32 GB. The default value is 19 which results in a slab size of 2 GB. This allocator manages the space VDO uses to store user data. <p>The maximum number of slabs in the system is 8192, so this value determines the maximum physical size of a VDO volume. One slab is the minimum amount by which a VDO volume can be grown. Smaller slabs also increase the potential for parallelism if the device has multiple physical threads. Therefore, this value should be set as small as possible, given the eventual maximal size of the volume.</p> </dd> 
<dt><b>--uds-memory-size=<i>gigabytes</i></b></dt> 
<dd>Specify the amount of memory, in gigabytes, to devote to the index. Accepted options are .25, .5, .75, and all positive integers.</dd> 
<dt><b>--uds-sparse</b></dt> 
<dd>Specify whether or not to use a sparse index.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Describe what is being formatted and with what parameters.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of vdoformat.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vdo</b>(8).</p>

---
title: "vdoaudit(8)"
name: "vdoaudit"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdoaudit/"
description: "vdoaudit – confirm the reference counts of a VDO device"
---

<p>vdoaudit – confirm the reference counts of a VDO device</p> <h2>SYNOPSIS</h2>
<pre><code>vdoaudit [options...] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>vdoaudit</b> adds up the logical block references to all physical blocks of a VDO device found in <i>filename</i>, then compares that sum to the stored number of logical blocks. It also confirms all of the actual reference counts on all physical blocks against the stored reference counts. Finally, it validates that the slab summary approximation of the free blocks in each slab is correct.</p>
<p><i>filename</i> must be the path of the VDODataLV as described in <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7).</p>
<p>If --verbose is specified, a line item will be reported for each inconsistency; otherwise a summary of the problems will be displayed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this help message and exit.</dd> 
<dt><b>--summary</b></dt> 
<dd>Display a summary of any problems found on the volume.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display a line item for each inconsistency found on the volume.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of vdoaudit.</dd>
</dl> <h2>EXAMPLE</h2>
<pre># lvchange -ay vdo1/vdo0pool_vdata
# vdoaudit --verbose /dev/mapper/vdo1-vdo0pool_vdata
# lvchange -an vdo1/vdo0pool_vdata</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8)</p>

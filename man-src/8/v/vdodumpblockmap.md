---
title: "vdodumpblockmap(8)"
name: "vdodumpblockmap"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdodumpblockmap/"
description: "vdodumpblockmap – dump the LBA->PBA mappings of a VDO device"
---

<p>vdodumpblockmap – dump the LBA-&gt;PBA mappings of a VDO device</p> <h2>SYNOPSIS</h2>
<pre><code>vdodumpblockmap [--lba=lba] filename</code></pre><h2>DESCRIPTION</h2>
<p><b>vdodumpblockmap</b> dumps all (or only the specified) LBA-&gt;PBA mappings from a cleanly shut down VDO device.</p>
<p><i>filename</i> must be the path of the VDODataLV as described in <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this help message and exit.</dd> 
<dt><b>--lba</b></dt> 
<dd>Dump only the mapping for the specified LBA.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of vdodumpblockmap.</dd>
</dl> <h2>EXAMPLE</h2>
<pre># lvchange -ay vdo1/vdo0pool_vdata
# vdodumpblockmap /dev/mapper/vdo1-vdo0pool_vdata
# lvchange -an vdo1/vdo0pool_vdata</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8)</p>

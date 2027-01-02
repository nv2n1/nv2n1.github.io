---
title: "vdodumpmetadata(8)"
name: "vdodumpmetadata"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdodumpmetadata/"
description: "vdodumpmetadata – dump the metadata regions from a VDO device"
---

<p>vdodumpmetadata – dump the metadata regions from a VDO device</p> <h2>SYNOPSIS</h2>
<pre><code>vdodumpmetadata [--no-block-map] [--lbn=lbn] vdoBacking outputFile</code></pre><h2>DESCRIPTION</h2>
<p><b>vdodumpmetadata</b> dumps the metadata regions of a VDO device to another file, to enable save and transfer of metadata from a VDO without transfer of the entire backing store.</p>
<p><i>vdoBacking</i> must be the path of the VDODataLV as described in <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7).</p>
<p><b>vdodumpmetadata</b> will produce a large output file. The expected size is roughly equal to VDO's metadata size. A rough estimate of the storage needed is 1.4 GB per TB of logical space.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--no-block-map</dt> 
<dd>Omit the block map. The output file will be of size no higher than 130MB + (9 MB per slab).</dd> 
<dt>--lbn</dt> 
<dd>Saves the block map page associated with the specified LBN in the output file. This option may be specified up to 255 times. Implies --no-block-map.</dd>
</dl> <h2>EXAMPLE</h2>
<pre># lvchange -ay vdo1/vdo0pool_vdata
# vdodumpmetadata /dev/mapper/vdo1-vdo0pool_vdata vdo1-meta-dump
# lvchange -an vdo1/vdo0pool_vdata</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b>vdodebugmetadata</b>(8)</p>

---
title: "vdolistmetadata(8)"
name: "vdolistmetadata"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdolistmetadata/"
description: "vdolistmetadata – list the metadata regions on a VDO device"
---

<p>vdolistmetadata – list the metadata regions on a VDO device</p> <h2>SYNOPSIS</h2>
<pre><code>vdolistmetadata filename</code></pre><h2>DESCRIPTION</h2>
<p><b>vdolistmetadata</b> lists the metadata regions of a VDO device as ranges of block numbers. Each range is on a separate line of the form:</p>
<pre>  startBlock .. endBlock: label
</pre>
<p>Both endpoints are included in the range, and are the zero-based indexes of 4KB VDO metadata blocks on the backing device.</p>

<p><i>filename</i> must be the path of the VDODataLV as described in <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of vdolistmetadata.</dd>
</dl> <h2>EXAMPLE</h2>
<pre># lvchange -ay vdo1/vdo0pool_vdata
# vdolistmetadata /dev/mapper/vdo1-vdo0pool_vdata
# lvchange -an vdo1/vdo0pool_vdata</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8)</p>

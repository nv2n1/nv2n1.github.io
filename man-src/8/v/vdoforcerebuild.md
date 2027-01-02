---
title: "vdoforcerebuild(8)"
name: "vdoforcerebuild"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vdoforcerebuild/"
description: "vdoforcerebuild – prepare a VDO device to exit read-only mode"
---

<p>vdoforcerebuild – prepare a VDO device to exit read-only mode</p> <h2>SYNOPSIS</h2>
<pre><code>vdoforcerebuild filename</code></pre><h2>DESCRIPTION</h2>
<p><b>vdoforcerebuild</b> forces an existing VDO device to exit read-only mode and to attempt to regenerate as much metadata as possible.</p>
<p><i>filename</i> must be the path of the VDODataLV as described in <b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7). Since <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8) will only mount that as read-only, a writable version of that device must be manually created, as shown in the example below.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of vdoforcerebuild.</dd>
</dl> <h2>EXAMPLE</h2>
<pre># lvchange -ay vdo1/vdo0pool_vdata
# dmsetup table vdo1-vdo0pool_vdata &gt; vdata.table
# lvchange -an vdo1/vdo0pool_vdata
# dmsetup create vdo1-vdo0pool_vdata --table &quot;`cat vdata.table`&quot;
# vdoforcerebuild /dev/mapper/vdo1-vdo0pool_vdata
# dmsetup remove vdo1-vdo0pool_vdata</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lvmvdo/">lvmvdo</a></b>(7), <b><a href="/docs/linux/man/8-lvchange/">lvchange</a></b>(8), <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8)</p>

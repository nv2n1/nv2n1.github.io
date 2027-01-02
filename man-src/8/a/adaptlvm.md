---
title: "adaptlvm(8)"
name: "adaptlvm"
section: "8"
letter: "a"
url: "/docs/linux/man/8-adaptlvm/"
description: "adaptlvm – Adapts an LVMVDO base storage to RW"
---

<p>adaptlvm – Adapts an LVMVDO base storage to RW</p> <h2>SYNOPSIS</h2>
<pre><code>adaptlvm filename</code></pre><h2>DESCRIPTION</h2>
<p><b>adaptlvm</b> Tears down an LVMVDO stack to expose the VDO backing device as read only.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>setRW</b></dt> 
<dd>Set the backing storage as Read/Write</dd> 
<dt><b>setRO</b></dt> 
<dd>Sets the backing storage back to Read-Only</dd> 
<dt><b>volume_group/logical_volume</b></dt> 
<dd>The volume group name and logical volume name for the LVMVDO volume</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vdo</b>(8).</p>

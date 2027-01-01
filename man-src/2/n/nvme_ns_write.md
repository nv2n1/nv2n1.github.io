---
title: "nvme_ns_write(2)"
name: "nvme_ns_write"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_write/"
description: "nvme_ns_write – Write to a namespace"
---

<p>nvme_ns_write – Write to a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_write (nvme_ns_t n , void *buf , off_t offset , size_t count );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd> 
<dt>buf</dt> 
<dd>Buffer with data to be written</dd> 
<dt>offset</dt> 
<dd>LBA offset of <i>n</i></dd> 
<dt>count</dt> 
<dd>Number of sectors in <i>buf</i></dd>
</dl> <h2>RETURN</h2>
<p>Number of sectors written or -1 on error</p>

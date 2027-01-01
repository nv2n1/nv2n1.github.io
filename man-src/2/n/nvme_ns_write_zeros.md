---
title: "nvme_ns_write_zeros(2)"
name: "nvme_ns_write_zeros"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_write_zeros/"
description: "nvme_ns_write_zeros – Write zeros to a namespace"
---

<p>nvme_ns_write_zeros – Write zeros to a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_write_zeros (nvme_ns_t n , off_t offset , size_t count );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd> 
<dt>offset</dt> 
<dd>LBA offset in <i>n</i></dd> 
<dt>count</dt> 
<dd>Number of sectors to be written</dd>
</dl> <h2>RETURN</h2>
<p>Number of sectors written</p>

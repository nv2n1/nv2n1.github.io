---
title: "nvme_ns_verify(2)"
name: "nvme_ns_verify"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_verify/"
description: "nvme_ns_verify – Verify data on a namespace"
---

<p>nvme_ns_verify – Verify data on a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_verify (nvme_ns_t n , off_t offset , size_t count );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd> 
<dt>offset</dt> 
<dd>LBA offset of <i>n</i></dd> 
<dt>count</dt> 
<dd>Number of sectors to be verified</dd>
</dl> <h2>RETURN</h2>
<p>Number of sectors verified</p>

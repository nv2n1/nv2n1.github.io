---
title: "nvme_ns_write_uncorrectable(2)"
name: "nvme_ns_write_uncorrectable"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_write_uncorrectable/"
description: "nvme_ns_write_uncorrectable – Issus a 'write uncorrectable' command"
---

<p>nvme_ns_write_uncorrectable – Issus a 'write uncorrectable' command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_write_uncorrectable (nvme_ns_t n , off_t offset , size_t count );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd> 
<dt>offset</dt> 
<dd>LBA offset in <i>n</i></dd> 
<dt>count</dt> 
<dd>Number of sectors to be written</dd>
</dl> <h2>RETURN</h2>
<p>Number of sectors written</p>

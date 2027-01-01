---
title: "nvme_ns_get_eui64(2)"
name: "nvme_ns_get_eui64"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_get_eui64/"
description: "nvme_ns_get_eui64 – 64-bit eui of a namespace"
---

<p>nvme_ns_get_eui64 – 64-bit eui of a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>const uint8_t * nvme_ns_get_eui64 (nvme_ns_t n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd>
</dl> <h2>RETURN</h2>
<p>A pointer to the 64-bit eui</p>

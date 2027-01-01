---
title: "nvme_ns_get_csi(2)"
name: "nvme_ns_get_csi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_get_csi/"
description: "nvme_ns_get_csi – Command set identifier of a namespace"
---

<p>nvme_ns_get_csi – Command set identifier of a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>enum nvme_csi nvme_ns_get_csi (nvme_ns_t n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd>
</dl> <h2>RETURN</h2>
<p>The namespace's command set identifier in use</p>

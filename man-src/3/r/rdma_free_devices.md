---
title: "rdma_free_devices(3)"
name: "rdma_free_devices"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_free_devices/"
description: "rdma_free_devices – Frees the list of devices returned by rdma_get_devices."
---

<p>rdma_free_devices – Frees the list of devices returned by rdma_get_devices.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
void rdma_free_devices (struct ibv_context **list);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>list</dt> 
<dd>List of devices returned from rdma_get_devices.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Frees the device array returned by rdma_get_devices.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_get_devices/">rdma_get_devices</a>(3)</p>

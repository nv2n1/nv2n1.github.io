---
title: "rdma_get_devices(3)"
name: "rdma_get_devices"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_get_devices/"
description: "rdma_get_devices – Get a list of RDMA devices currently available."
---

<p>rdma_get_devices – Get a list of RDMA devices currently available.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
struct ibv_context ** rdma_get_devices (int *num_devices);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>num_devices</dt> 
<dd>If non-NULL, set to the number of devices returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Return a NULL-terminated array of opened RDMA devices. Callers can use this routine to allocate resources on specific RDMA devices that will be shared across multiple rdma_cm_id's.</p> <h2>RETURN VALUE</h2>
<p>Returns an array of available RDMA devices, or NULL if the request fails. On failure, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>The returned array must be released by calling rdma_free_devices. Devices remain opened while the librdmacm is loaded.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_free_devices/">rdma_free_devices</a>(3)</p>

---
title: "rdma_get_local_addr(3)"
name: "rdma_get_local_addr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_get_local_addr/"
description: "rdma_get_local_addr – Returns the local IP address of a bound rdma_cm_id."
---

<p>rdma_get_local_addr – Returns the local IP address of a bound rdma_cm_id.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
struct sockaddr * rdma_get_local_addr (struct rdma_cm_id *id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>RDMA identifier.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the local IP address for an rdma_cm_id that has been bound to a local device.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the local sockaddr address of the rdma_cm_id. If the rdma_cm_id is not bound to an address, the contents of the sockaddr structure will be set to all zeroes.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_bind_addr/">rdma_bind_addr</a>(3), <a href="/docs/linux/man/3-rdma_resolve_addr/">rdma_resolve_addr</a>(3), <a href="/docs/linux/man/3-rdma_get_src_port/">rdma_get_src_port</a>(3), <a href="/docs/linux/man/3-rdma_get_dst_port/">rdma_get_dst_port</a>(3), <a href="/docs/linux/man/3-rdma_get_peer_addr/">rdma_get_peer_addr</a>(3)</p>

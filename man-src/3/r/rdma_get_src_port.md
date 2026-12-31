---
title: "rdma_get_src_port(3)"
name: "rdma_get_src_port"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_get_src_port/"
description: "rdma_get_src_port – Returns the local port number of a bound rdma_cm_id."
---

<p>rdma_get_src_port – Returns the local port number of a bound rdma_cm_id.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
uint16_t rdma_get_src_port (struct rdma_cm_id *id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>RDMA identifier.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the local port number for an rdma_cm_id that has been bound to a local address.</p> <h2>RETURN VALUE</h2>
<p>Returns the 16-bit port identifier associated with the local endpoint. If the rdma_cm_id is not bound to a port, the returned value is 0.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_bind_addr/">rdma_bind_addr</a>(3), <a href="/docs/linux/man/3-rdma_resolve_addr/">rdma_resolve_addr</a>(3), <a href="/docs/linux/man/3-rdma_get_dst_port/">rdma_get_dst_port</a>(3), <a href="/docs/linux/man/3-rdma_get_local_addr/">rdma_get_local_addr</a>(3), <a href="/docs/linux/man/3-rdma_get_peer_addr/">rdma_get_peer_addr</a>(3)</p>

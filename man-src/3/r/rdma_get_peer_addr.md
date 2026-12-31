---
title: "rdma_get_peer_addr(3)"
name: "rdma_get_peer_addr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_get_peer_addr/"
description: "rdma_get_peer_addr – Returns the remote IP address of a bound rdma_cm_id."
---

<p>rdma_get_peer_addr – Returns the remote IP address of a bound rdma_cm_id.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
struct sockaddr * rdma_get_peer_addr (struct rdma_cm_id *id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>RDMA identifier.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Returns the remote IP address associated with an rdma_cm_id.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the sockaddr address of the connected peer. If the rdma_cm_id is not connected, the contents of the sockaddr structure will be set to all zeroes.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_resolve_addr/">rdma_resolve_addr</a>(3), <a href="/docs/linux/man/3-rdma_get_src_port/">rdma_get_src_port</a>(3), <a href="/docs/linux/man/3-rdma_get_dst_port/">rdma_get_dst_port</a>(3), <a href="/docs/linux/man/3-rdma_get_local_addr/">rdma_get_local_addr</a>(3)</p>

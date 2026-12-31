---
title: "rdma_resolve_route(3)"
name: "rdma_resolve_route"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_resolve_route/"
description: "rdma_resolve_route – Resolve the route information needed to establish a connection."
---

<p>rdma_resolve_route – Resolve the route information needed to establish a connection.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_resolve_route (struct rdma_cm_id *id, int timeout_ms);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>RDMA identifier.</dd> 
<dt>timeout_ms</dt> 
<dd>Time to wait for resolution to complete.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Resolves an RDMA route to the destination address in order to establish a connection. The destination address must have already been resolved by calling rdma_resolve_addr.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>This is called on the client side of a connection after calling rdma_resolve_addr, but before calling rdma_connect.</p> <h2>INFINIBAND SPECIFIC</h2>
<p>This call obtains a path record that is used by the connection.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_resolve_addr/">rdma_resolve_addr</a>(3), <a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a>(3), <a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3)</p>

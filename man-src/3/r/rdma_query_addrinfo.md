---
title: "rdma_query_addrinfo(3)"
name: "rdma_query_addrinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_query_addrinfo/"
description: "RDMA_QUERY_ADDRINFO – Query the resolved address information."
---

<p>RDMA_QUERY_ADDRINFO - Query the resolved address information.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_query_addrinfo(struct rdma_cm_id *id, struct rdma_addrinfo **info);</code></pre><h2>ARGUMENTS</h2>
<p>id RDMA identifier.</p>
<p>info A pointer to a linked list of rdma_addrinfo structures containing resolved information.</p> <h2>DESCRIPTION</h2>
<p>This function retrieves the resulting rdma_addrinfo structures from a successful rdma_resolve_addrinfo() operation.</p> <h2>RETURN VALUE</h2>
<p>On success 0 is returned, info contains a resolved address information On error -1 is returned, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>The info must be released with rdma_freeaddrinfo(3)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_getaddrinfo/">rdma_getaddrinfo</a>(3), rdma_freeaddrinfo(3), rdma_resolve_addrinfo(3)</p> <h2>AUTHOR</h2>
<p>Mark Zhang &lt;&lt;markzhang@nvidia.com&gt;&gt;</p>

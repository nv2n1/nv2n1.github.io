---
title: "rdma_freeaddrinfo(3)"
name: "rdma_freeaddrinfo"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_freeaddrinfo/"
description: "RDMA_FREEADDRINFO – Frees the list of rdma_addrinfo structures returned by rdma_getaddrinfo"
---

<p>RDMA_FREEADDRINFO - Frees the list of rdma_addrinfo structures returned by rdma_getaddrinfo</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
void rdma_freeaddrinfo (struct rdma_addrinfo *res);</code></pre><h2>ARGUMENTS</h2>
<p>res List of rdma_addrinfo structures returned by rdma_getaddrinfo.</p> <h2>DESCRIPTION</h2>
<p>Frees the list of rdma_addrinfo structures returned by rdma_getaddrinfo.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_getaddrinfo/">rdma_getaddrinfo</a>(3)</p> <h2>AUTHOR</h2>
<p>Mark Zhang &lt;&lt;markzhang@nvidia.com&gt;&gt;</p>

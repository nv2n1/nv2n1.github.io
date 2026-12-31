---
title: "rdma_destroy_ep(3)"
name: "rdma_destroy_ep"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_destroy_ep/"
description: "rdma_destroy_ep – Release a communication identifier."
---

<p>rdma_destroy_ep – Release a communication identifier.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
void rdma_destroy_ep (struct rdma_cm_id *id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>The communication identifier to destroy.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Destroys the specified rdma_cm_id and all associated resources</p> <h2>NOTES</h2>
<p>rdma_destroy_ep will automatically destroy any QP and SRQ associated with the rdma_cm_id.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_create_ep/">rdma_create_ep</a>(3)</p>

---
title: "rdma_destroy_srq(3)"
name: "rdma_destroy_srq"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_destroy_srq/"
description: "rdma_destroy_srq – Deallocate a SRQ."
---

<p>rdma_destroy_srq – Deallocate a SRQ.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_verbs.h&gt;
void rdma_destroy_srq (struct rdma_cm_id *id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>RDMA identifier.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Destroy an SRQ allocated on the rdma_cm_id.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>NOTES</h2>
<p>Users should destroy any SRQ associated with an rdma_cm_id before destroying the ID.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_create_srq/">rdma_create_srq</a>(3), <a href="/docs/linux/man/3-rdma_destroy_id/">rdma_destroy_id</a>(3), <a href="/docs/linux/man/3-ibv_destroy_srq/">ibv_destroy_srq</a>(3)</p>

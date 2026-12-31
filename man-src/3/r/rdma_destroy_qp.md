---
title: "rdma_destroy_qp(3)"
name: "rdma_destroy_qp"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_destroy_qp/"
description: "rdma_destroy_qp – Deallocate a QP."
---

<p>rdma_destroy_qp – Deallocate a QP.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
void rdma_destroy_qp (struct rdma_cm_id *id);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>RDMA identifier.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Destroy a QP allocated on the rdma_cm_id.</p> <h2>NOTES</h2>
<p>Users must destroy any QP associated with an rdma_cm_id before destroying the ID.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_create_qp/">rdma_create_qp</a>(3), <a href="/docs/linux/man/3-rdma_destroy_id/">rdma_destroy_id</a>(3), <a href="/docs/linux/man/3-ibv_destroy_qp/">ibv_destroy_qp</a>(3)</p>

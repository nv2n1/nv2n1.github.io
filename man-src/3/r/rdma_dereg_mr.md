---
title: "rdma_dereg_mr(3)"
name: "rdma_dereg_mr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_dereg_mr/"
description: "rdma_dereg_mr – deregisters a registered memory region."
---

<p>rdma_dereg_mr – deregisters a registered memory region.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_verbs.h&gt;
int rdma_dereg_mr (struct ibv_mr *mr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>mr</dt> 
<dd>A reference to a registered memory buffer.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Deregisters a memory buffer that had been registered for RDMA or message operations. A user should call rdma_dereg_mr for all registered memory associated with an rdma_cm_id before destroying the rdma_cm_id.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>All memory registered with an rdma_cm_id is associated with the protection domain associated with the id. Users must deregister all registered memory before the protection domain can be destroyed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_create_id/">rdma_create_id</a>(3), <a href="/docs/linux/man/3-rdma_create_ep/">rdma_create_ep</a>(3), <a href="/docs/linux/man/3-rdma_destroy_id/">rdma_destroy_id</a>(3), <a href="/docs/linux/man/3-rdma_destroy_ep/">rdma_destroy_ep</a>(3), <a href="/docs/linux/man/3-rdma_reg_msgs/">rdma_reg_msgs</a>(3), <a href="/docs/linux/man/3-rdma_reg_read/">rdma_reg_read</a>(3), <a href="/docs/linux/man/3-rdma_reg_write/">rdma_reg_write</a>(3), <a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a>(3), <a href="/docs/linux/man/3-ibv_dereg_mr/">ibv_dereg_mr</a>(3)</p>

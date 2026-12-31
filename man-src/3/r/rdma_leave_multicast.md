---
title: "rdma_leave_multicast(3)"
name: "rdma_leave_multicast"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_leave_multicast/"
description: "rdma_leave_multicast – Leaves a multicast group."
---

<p>rdma_leave_multicast – Leaves a multicast group.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_leave_multicast (struct rdma_cm_id *id, struct sockaddr *addr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>Communication identifier associated with the request.</dd> 
<dt>addr</dt> 
<dd>Multicast address identifying the group to leave.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Leaves a multicast group and detaches an associated QP from the group.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>Calling this function before a group has been fully joined results in canceling the join operation. Users should be aware that messages received from the multicast group may stilled be queued for completion processing immediately after leaving a multicast group. Destroying an rdma_cm_id will automatically leave all multicast groups.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_join_multicast/">rdma_join_multicast</a>(3), <a href="/docs/linux/man/3-rdma_destroy_qp/">rdma_destroy_qp</a>(3)</p>

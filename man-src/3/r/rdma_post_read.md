---
title: "rdma_post_read(3)"
name: "rdma_post_read"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_post_read/"
description: "rdma_post_read – post an RDMA read work request."
---

<p>rdma_post_read – post an RDMA read work request.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_verbs.h&gt;
int rdma_post_read (struct rdma_cm_id *id, void *context, void *addr, size_t length, struct ibv_mr *mr, int flags, uint64_t remote_addr, uint32_t rkey);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>A reference to a communication identifier where the request will be posted.</dd> 
<dt>context</dt> 
<dd>User-defined context associated with the request.</dd> 
<dt>addr</dt> 
<dd>The address of the local destination of the read request.</dd> 
<dt>length</dt> 
<dd>The length of the read operation.</dd> 
<dt>mr</dt> 
<dd>Registered memory region associated with the local buffer.</dd> 
<dt>flags</dt> 
<dd>Optional flags used to control the read operation.</dd> 
<dt>remote_addr</dt> 
<dd>The address of the remote registered memory to read from.</dd> 
<dt>rkey</dt> 
<dd>The registered memory key associated with the remote address.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Posts a work request to the send queue of the queue pair associated with the rdma_cm_id. The contents of the remote memory region will be read into the local data buffer.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>For a list of supported flags, see ibv_post_send. Both the remote and local data buffers must have been registered before the read is issued, and the buffers must remain registered until the read completes.</p>
<p>Read operations may not be posted to an rdma_cm_id or the corresponding queue pair until it has been connected.</p>
<p>The user-defined context associated with the read request will be returned to the user through the work completion wr_id, work request identifier, field.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a>(3), <a href="/docs/linux/man/3-rdma_accept/">rdma_accept</a>(3), <a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a>(3), <a href="/docs/linux/man/3-rdma_post_readv/">rdma_post_readv</a>(3), <a href="/docs/linux/man/3-rdma_reg_read/">rdma_reg_read</a>(3), <a href="/docs/linux/man/3-rdma_reg_msgs/">rdma_reg_msgs</a>(3)</p>

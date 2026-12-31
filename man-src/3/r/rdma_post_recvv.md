---
title: "rdma_post_recvv(3)"
name: "rdma_post_recvv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_post_recvv/"
description: "rdma_post_recvv – post a work request to receive incoming messages."
---

<p>rdma_post_recvv – post a work request to receive incoming messages.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_verbs.h&gt;
int rdma_post_recvv (struct rdma_cm_id *id, void *context, struct ibv_sge *sgl, int nsge);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>A reference to a communication identifier where the message buffer(s) will be posted.</dd> 
<dt>context</dt> 
<dd>User-defined context associated with the request.</dd> 
<dt>sgl</dt> 
<dd>A scatter-gather list of memory buffers posted as a single request.</dd> 
<dt>nsge</dt> 
<dd>The number of scatter-gather entries in the sgl array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Posts a single work request to the receive queue of the queue pair associated with the rdma_cm_id. The posted buffers will be queued to receive an incoming message sent by the remote peer.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>The user is responsible for ensuring that the receive is posted, and the total buffer space is large enough to contain all sent data before the peer posts the corresponding send message. The message buffers must have been registered before being posted, and the buffers must remain registered until the receive completes.</p>
<p>Messages may be posted to an rdma_cm_id only after a queue pair has been associated with it. A queue pair is bound to an rdma_cm_id after calling rdma_create_ep or rdma_create_qp, if the rdma_cm_id is allocated using rdma_create_id.</p>
<p>The user-defined context associated with the receive request will be returned to the user through the work completion wr_id, work request identifier, field.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_create_id/">rdma_create_id</a>(3), <a href="/docs/linux/man/3-rdma_create_ep/">rdma_create_ep</a>(3), <a href="/docs/linux/man/3-rdma_create_qp/">rdma_create_qp</a>(3), <a href="/docs/linux/man/3-rdma_reg_read/">rdma_reg_read</a>(3), <a href="/docs/linux/man/3-ibv_reg_mr/">ibv_reg_mr</a>(3), <a href="/docs/linux/man/3-ibv_dereg_mr/">ibv_dereg_mr</a>(3), <a href="/docs/linux/man/3-rdma_post_recv/">rdma_post_recv</a>(3), <a href="/docs/linux/man/3-rdma_post_send/">rdma_post_send</a>(3)</p>

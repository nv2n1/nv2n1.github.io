---
title: "rdma_post_sendv(3)"
name: "rdma_post_sendv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_post_sendv/"
description: "rdma_post_sendv – post a work request to send a message."
---

<p>rdma_post_sendv – post a work request to send a message.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_verbs.h&gt;
int rdma_post_sendv (struct rdma_cm_id *id, void *context, struct ibv_sge *slg, int nsge, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>A reference to a communication identifier where the message buffer will be posted.</dd> 
<dt>context</dt> 
<dd>User-defined context associated with the request.</dd> 
<dt>slg</dt> 
<dd>A scatter-gather list of memory buffers posted as a single request.</dd> 
<dt>nsge</dt> 
<dd>The number of scatter-gather entries in the slg array.</dd> 
<dt>flags</dt> 
<dd>Optional flags used to control the send operation.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Posts a work request to the send queue of the queue pair associated with the rdma_cm_id. The contents of the posted buffers will be sent to the remote peer of a connection.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>The user is responsible for ensuring that the remote peer has queued a receive request before issuing the send operations. For a list of supported flags, see ibv_post_send. Unless the send request is using inline data, the message buffers must have been registered before being posted, and the buffers must remain registered until the send completes.</p>
<p>Send operations may not be posted to an rdma_cm_id or the corresponding queue pair until it has been connected.</p>
<p>The user-defined context associated with the send request will be returned to the user through the work completion wr_id, work request identifier, field.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a>(3), <a href="/docs/linux/man/3-rdma_accept/">rdma_accept</a>(3), <a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a>(3), <a href="/docs/linux/man/3-rdma_post_send/">rdma_post_send</a>(3), <a href="/docs/linux/man/3-rdma_post_recv/">rdma_post_recv</a>(3)</p>

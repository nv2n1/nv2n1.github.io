---
title: "rdma_post_send(3)"
name: "rdma_post_send"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_post_send/"
description: "rdma_post_send – post a work request to send a message."
---

<p>rdma_post_send – post a work request to send a message.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_verbs.h&gt;
int rdma_post_send (struct rdma_cm_id *id, void *context, void *addr, size_t length, struct ibv_mr *mr, int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>A reference to a communication identifier where the message buffer will be posted.</dd> 
<dt>context</dt> 
<dd>User-defined context associated with the request.</dd> 
<dt>addr</dt> 
<dd>The address of the memory buffer to post.</dd> 
<dt>length</dt> 
<dd>The length of the memory buffer.</dd> 
<dt>mr</dt> 
<dd>Optional registered memory region associated with the posted buffer.</dd> 
<dt>flags</dt> 
<dd>Optional flags used to control the send operation.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Posts a work request to the send queue of the queue pair associated with the rdma_cm_id. The contents of the posted buffer will be sent to the remote peer of a connection.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>The user is responsible for ensuring that the remote peer has queued a receive request before issuing the send operations. For a list of supported flags, see ibv_post_send. Unless the send request is using inline data, the message buffer must have been registered before being posted, with the mr parameter referencing the registration. The buffer must remain registered until the send completes.</p>
<p>Send operations may not be posted to an rdma_cm_id or the corresponding queue pair until it has been connected.</p>
<p>The user-defined context associated with the send request will be returned to the user through the work completion wr_id, work request identifier, field.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a>(3), <a href="/docs/linux/man/3-rdma_accept/">rdma_accept</a>(3), <a href="/docs/linux/man/3-ibv_post_send/">ibv_post_send</a>(3), <a href="/docs/linux/man/3-rdma_post_sendv/">rdma_post_sendv</a>(3), <a href="/docs/linux/man/3-rdma_post_recv/">rdma_post_recv</a>(3)</p>

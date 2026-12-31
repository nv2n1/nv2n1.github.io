---
title: "rdma_ack_cm_event(3)"
name: "rdma_ack_cm_event"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_ack_cm_event/"
description: "rdma_ack_cm_event – Free a communication event."
---

<p>rdma_ack_cm_event – Free a communication event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_ack_cm_event (struct rdma_cm_event *event);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>event</dt> 
<dd>Event to be released.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>All events which are allocated by rdma_get_cm_event must be released, there should be a one-to-one correspondence between successful gets and acks. This call frees the event structure and any memory that it references.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3), <a href="/docs/linux/man/3-rdma_destroy_id/">rdma_destroy_id</a>(3)</p>

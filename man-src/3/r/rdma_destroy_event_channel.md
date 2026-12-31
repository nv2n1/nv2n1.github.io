---
title: "rdma_destroy_event_channel(3)"
name: "rdma_destroy_event_channel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_destroy_event_channel/"
description: "rdma_destroy_event_channel – Close an event communication channel."
---

<p>rdma_destroy_event_channel – Close an event communication channel.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
void rdma_destroy_event_channel (struct rdma_event_channel *channel);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>channel</dt> 
<dd>The communication channel to destroy.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Release all resources associated with an event channel and closes the associated file descriptor.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>NOTES</h2>
<p>All rdma_cm_id's associated with the event channel must be destroyed, and all returned events must be acked before calling this function.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_create_event_channel/">rdma_create_event_channel</a>(3), <a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3), <a href="/docs/linux/man/3-rdma_ack_cm_event/">rdma_ack_cm_event</a>(3)</p>

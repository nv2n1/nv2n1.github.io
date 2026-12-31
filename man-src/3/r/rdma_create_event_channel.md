---
title: "rdma_create_event_channel(3)"
name: "rdma_create_event_channel"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_create_event_channel/"
description: "rdma_create_event_channel – Open a channel used to report communication events."
---

<p>rdma_create_event_channel – Open a channel used to report communication events.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
struct rdma_event_channel * rdma_create_event_channel (void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>void</dt> 
<dd>no arguments</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Asynchronous events are reported to users through event channels.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the created event channel, or NULL if the request fails. On failure, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>Event channels are used to direct all events on an rdma_cm_id. For many clients, a single event channel may be sufficient, however, when managing a large number of connections or cm_id's, users may find it useful to direct events for different cm_id's to different channels for processing.</p>
<p>All created event channels must be destroyed by calling rdma_destroy_event_channel. Users should call rdma_get_cm_event to retrieve events on an event channel.</p>
<p>Each event channel is mapped to a file descriptor. The associated file descriptor can be used and manipulated like any other fd to change its behavior. Users may make the fd non-blocking, poll or select the fd, etc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3), <a href="/docs/linux/man/3-rdma_destroy_event_channel/">rdma_destroy_event_channel</a>(3)</p>

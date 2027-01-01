---
title: "rdma_write_cm_event(3)"
name: "rdma_write_cm_event"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_write_cm_event/"
description: "RDMA_WRITE_CM_EVENT – Write an event into a CM."
---

<p>RDMA_WRITE_CM_EVENT - Write an event into a CM.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_write_cm_event(struct rdma_cm_id *id, enum rdma_cm_event_type event, int status, uint64_t arg);</code></pre><h2>ARGUMENTS</h2>
<p>id The RDMA identifier associated with the reported rdma_cm_event.</p>
<p>event The communication event value to report. This should be set to RDMA_CM_EVENT_USER.</p>
<p>status The status value reported in the rdma_cm_event.</p>
<p>arg A user-specified value reported in the rdma_cm_event.</p> <h2>DESCRIPTION</h2>
<p>Write an event into a CM, with a status and an argument.</p> <h2>RETURN VALUE</h2>
<p>On success 0 is returned, on error -1 is returned, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>This call allows an application to write a user-defined event to the event channel associated with the specified rdma_cm_id. Valid user events are: RDMA_CM_EVENT_USER. Applications may use this for internal signaling purposes, such as waking a thread blocked on the event channel.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3)</p> <h2>AUTHOR</h2>
<p>Mark Zhang &lt;&lt;markzhang@nvidia.com&gt;&gt;</p>

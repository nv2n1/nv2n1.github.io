---
title: "rdma_migrate_id(3)"
name: "rdma_migrate_id"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_migrate_id/"
description: "rdma_migrate_id – Move a communication identifier to a different event channel."
---

<p>rdma_migrate_id – Move a communication identifier to a different event channel.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_migrate_id (struct rdma_cm_id *id, struct rdma_event_channel *channel);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>id</dt> 
<dd>An existing communication identifier to migrate.</dd> 
<dt>channel</dt> 
<dd>The communication channel that events associated with the allocated rdma_cm_id will be reported on. May be NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Migrates a communication identifier to a different event channel.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>This routine migrates a communication identifier to the specified event channel and moves any pending events associated with the rdma_cm_id to the new channel. Users should not poll for events on the rdma_cm_id's current event channel or invoke other routines on the rdma_cm_id while migrating between channels. This call will block while there are any unacknowledged events on the current event channel.</p>
<p>If the channel parameter is NULL, the specified rdma_cm_id will be placed into synchronous operation mode. All calls on the id will block until the operation completes.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_create_event_channel/">rdma_create_event_channel</a>(3), <a href="/docs/linux/man/3-rdma_create_id/">rdma_create_id</a>(3), <a href="/docs/linux/man/3-rdma_get_cm_event/">rdma_get_cm_event</a>(3)</p>

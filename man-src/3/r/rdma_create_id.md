---
title: "rdma_create_id(3)"
name: "rdma_create_id"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_create_id/"
description: "rdma_create_id – Allocate a communication identifier."
---

<p>rdma_create_id – Allocate a communication identifier.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_create_id (struct rdma_event_channel *channel, struct rdma_cm_id **id, void *context, enum rdma_port_space ps);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>channel</dt> 
<dd>The communication channel that events associated with the allocated rdma_cm_id will be reported on. This may be NULL.</dd> 
<dt>id</dt> 
<dd>A reference where the allocated communication identifier will be returned.</dd> 
<dt>context</dt> 
<dd>User specified context associated with the rdma_cm_id.</dd> 
<dt>ps</dt> 
<dd>RDMA port space.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Creates an identifier that is used to track communication information.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>Rdma_cm_id's are conceptually equivalent to a socket for RDMA communication. The difference is that RDMA communication requires explicitly binding to a specified RDMA device before communication can occur, and most operations are asynchronous in nature. Asynchronous communication events on an rdma_cm_id are reported through the associated event channel. If the channel parameter is NULL, the rdma_cm_id will be placed into synchronous operation. While operating synchronously, calls that result in an event will block until the operation completes. The event will be returned to the user through the rdma_cm_id structure, and be available for access until another rdma_cm call is made.</p>
<p>Users must release the rdma_cm_id by calling rdma_destroy_id.</p> <h2>PORT SPACE</h2>
<p>Details of the services provided by the different port spaces are outlined below.</p>
<dl> 
<dt>RDMA_PS_TCP</dt> 
<dd>Provides reliable, connection-oriented QP communication. Unlike TCP, the RDMA port space provides message, not stream, based communication.</dd> 
<dt>RDMA_PS_UDP</dt> 
<dd>Provides unreliable, connectionless QP communication. Supports both datagram and multicast communication.</dd> 
<dt>RDMA_PS_IB</dt> 
<dd>Provides for any IB services (UD, UC, RC, XRC, etc.).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-rdma_cm/">rdma_cm</a>(7), <a href="/docs/linux/man/3-rdma_create_event_channel/">rdma_create_event_channel</a>(3), <a href="/docs/linux/man/3-rdma_destroy_id/">rdma_destroy_id</a>(3), <a href="/docs/linux/man/3-rdma_get_devices/">rdma_get_devices</a>(3), <a href="/docs/linux/man/3-rdma_bind_addr/">rdma_bind_addr</a>(3), <a href="/docs/linux/man/3-rdma_resolve_addr/">rdma_resolve_addr</a>(3), <a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a>(3), <a href="/docs/linux/man/3-rdma_listen/">rdma_listen</a>(3), <a href="/docs/linux/man/3-rdma_set_option/">rdma_set_option</a>(3)</p>

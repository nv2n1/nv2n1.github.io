---
title: "rdma_get_cm_event(3)"
name: "rdma_get_cm_event"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdma_get_cm_event/"
description: "rdma_get_cm_event – Retrieves the next pending communication event."
---

<p>rdma_get_cm_event – Retrieves the next pending communication event.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rdma/rdma_cma.h&gt;
int rdma_get_cm_event (struct rdma_event_channel *channel, struct rdma_cm_event **event);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>channel</dt> 
<dd>Event channel to check for events.</dd> 
<dt>event</dt> 
<dd>Allocated information about the next communication event.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves a communication event. If no events are pending, by default, the call will block until an event is received.</p> <h2>RETURN VALUE</h2>
<p>Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.</p> <h2>NOTES</h2>
<p>The default synchronous behavior of this routine can be changed by modifying the file descriptor associated with the given channel. All events that are reported must be acknowledged by calling rdma_ack_cm_event. Destruction of an rdma_cm_id will block until related events have been acknowledged.</p> <h2>EVENT DATA</h2>
<p>Communication event details are returned in the rdma_cm_event structure. This structure is allocated by the rdma_cm and released by the rdma_ack_cm_event routine. Details of the rdma_cm_event structure are given below.</p>
<dl> 
<dt>id</dt> 
<dd>The rdma_cm identifier associated with the event. If the event type is RDMA_CM_EVENT_CONNECT_REQUEST, then this references a new id for that communication.</dd> 
<dt>listen_id</dt> 
<dd>For RDMA_CM_EVENT_CONNECT_REQUEST event types, this references the corresponding listening request identifier.</dd> 
<dt>event</dt> 
<dd>Specifies the type of communication event which occurred. See EVENT TYPES below.</dd> 
<dt>status</dt> 
<dd>Returns any asynchronous error information associated with an event. The status is zero if the operation was successful, otherwise the status value is non-zero and is either set to a negative errno or a transport specific value. For details on transport specific status values, see the event type information below.</dd> 
<dt>param</dt> 
<dd>Provides additional details based on the type of event. Users should select the conn or ud subfields based on the rdma_port_space of the rdma_cm_id associated with the event. See UD EVENT DATA and CONN EVENT DATA below.</dd>
</dl> <h2>UD EVENT DATA</h2>
<p>Event parameters related to unreliable datagram (UD) services: RDMA_PS_UDP and RDMA_PS_IPOIB. The UD event data is valid for RDMA_CM_EVENT_ESTABLISHED and RDMA_CM_EVENT_MULTICAST_JOIN events, unless stated otherwise.</p>
<dl> 
<dt>private_data</dt> 
<dd>References any user-specified data associated with RDMA_CM_EVENT_CONNECT_REQUEST or RDMA_CM_EVENT_ESTABLISHED events. The data referenced by this field matches that specified by the remote side when calling rdma_connect or rdma_accept. This field is NULL if the event does not include private data. The buffer referenced by this pointer is deallocated when calling rdma_ack_cm_event.</dd> 
<dt>private_data_len</dt> 
<dd>The size of the private data buffer. Users should note that the size of the private data buffer may be larger than the amount of private data sent by the remote side. Any additional space in the buffer will be zeroed out.</dd> 
<dt>ah_attr</dt> 
<dd>Address information needed to send data to the remote endpoint(s). Users should use this structure when allocating their address handle.</dd> 
<dt>qp_num</dt> 
<dd>QP number of the remote endpoint or multicast group.</dd> 
<dt>qkey</dt> 
<dd>QKey needed to send data to the remote endpoint(s).</dd>
</dl> <h2>CONN EVENT DATA</h2>
<p>Event parameters related to connected QP services: RDMA_PS_TCP. The connection related event data is valid for RDMA_CM_EVENT_CONNECT_REQUEST and RDMA_CM_EVENT_ESTABLISHED events, unless stated otherwise.</p>
<dl> 
<dt>private_data</dt> 
<dd>References any user-specified data associated with the event. The data referenced by this field matches that specified by the remote side when calling rdma_connect or rdma_accept. This field is NULL if the event does not include private data. The buffer referenced by this pointer is deallocated when calling rdma_ack_cm_event.</dd> 
<dt>private_data_len</dt> 
<dd>The size of the private data buffer. Users should note that the size of the private data buffer may be larger than the amount of private data sent by the remote side. Any additional space in the buffer will be zeroed out.</dd> 
<dt>responder_resources</dt> 
<dd>The number of responder resources requested of the recipient. This field matches the initiator depth specified by the remote node when calling rdma_connect and rdma_accept.</dd> 
<dt>initiator_depth</dt> 
<dd>The maximum number of outstanding RDMA read/atomic operations that the recipient may have outstanding. This field matches the responder resources specified by the remote node when calling rdma_connect and rdma_accept.</dd> 
<dt>flow_control</dt> 
<dd>Indicates if hardware level flow control is provided by the sender.</dd> 
<dt>retry_count</dt> 
<dd>For RDMA_CM_EVENT_CONNECT_REQUEST events only, indicates the number of times that the recipient should retry send operations.</dd> 
<dt>rnr_retry_count</dt> 
<dd>The number of times that the recipient should retry receiver not ready (RNR) NACK errors.</dd> 
<dt>srq</dt> 
<dd>Specifies if the sender is using a shared-receive queue.</dd> 
<dt>qp_num</dt> 
<dd>Indicates the remote QP number for the connection.</dd>
</dl> <h2>EVENT TYPES</h2>
<p>The following types of communication events may be reported.</p>
<dl> 
<dt>RDMA_CM_EVENT_ADDR_RESOLVED</dt> 
<dd>Address resolution (rdma_resolve_addr) completed successfully.</dd> 
<dt>RDMA_CM_EVENT_ADDR_ERROR</dt> 
<dd>Address resolution (rdma_resolve_addr) failed.</dd> 
<dt>RDMA_CM_EVENT_ROUTE_RESOLVED</dt> 
<dd>Route resolution (rdma_resolve_route) completed successfully.</dd> 
<dt>RDMA_CM_EVENT_ROUTE_ERROR</dt> 
<dd>Route resolution (rdma_resolve_route) failed.</dd> 
<dt>RDMA_CM_EVENT_CONNECT_REQUEST</dt> 
<dd>Generated on the passive side to notify the user of a new connection request.</dd> 
<dt>RDMA_CM_EVENT_CONNECT_RESPONSE</dt> 
<dd>Generated on the active side to notify the user of a successful response to a connection request. It is only generated on rdma_cm_id's that do not have a QP associated with them.</dd> 
<dt>RDMA_CM_EVENT_CONNECT_ERROR</dt> 
<dd>Indicates that an error has occurred trying to establish or a connection. May be generated on the active or passive side of a connection.</dd> 
<dt>RDMA_CM_EVENT_UNREACHABLE</dt> 
<dd>Generated on the active side to notify the user that the remote server is not reachable or unable to respond to a connection request. If this event is generated in response to a UD QP resolution request over InfiniBand, the event status field will contain an errno, if negative, or the status result carried in the IB CM SIDR REP message.</dd> 
<dt>RDMA_CM_EVENT_REJECTED</dt> 
<dd>Indicates that a connection request or response was rejected by the remote end point. The event status field will contain the transport specific reject reason if available. Under InfiniBand, this is the reject reason carried in the IB CM REJ message.</dd> 
<dt>RDMA_CM_EVENT_ESTABLISHED</dt> 
<dd>Indicates that a connection has been established with the remote end point.</dd> 
<dt>RDMA_CM_EVENT_DISCONNECTED</dt> 
<dd>The connection has been disconnected.</dd> 
<dt>RDMA_CM_EVENT_DEVICE_REMOVAL</dt> 
<dd>The local RDMA device associated with the rdma_cm_id has been removed. Upon receiving this event, the user must destroy the related rdma_cm_id.</dd> 
<dt>RDMA_CM_EVENT_MULTICAST_JOIN</dt> 
<dd>The multicast join operation (rdma_join_multicast) completed successfully.</dd> 
<dt>RDMA_CM_EVENT_MULTICAST_ERROR</dt> 
<dd>An error either occurred joining a multicast group, or, if the group had already been joined, on an existing group. The specified multicast group is no longer accessible and should be rejoined, if desired.</dd> 
<dt>RDMA_CM_EVENT_ADDR_CHANGE</dt> 
<dd>The network device associated with this ID through address resolution changed its HW address, eg following of bonding failover. This event can serve as a hint for applications who want the links used for their RDMA sessions to align with the network stack.</dd> 
<dt>RDMA_CM_EVENT_TIMEWAIT_EXIT</dt> 
<dd>The QP associated with a connection has exited its timewait state and is now ready to be re-used. After a QP has been disconnected, it is maintained in a timewait state to allow any in flight packets to exit the network. After the timewait state has completed, the rdma_cm will report this event.</dd> 
<dt>RDMA_CM_EVENT_ADDRINFO_RESOLVED</dt> 
<dd>Address information resolution (rdma_resolve_addrinfo) completed successfully.</dd> 
<dt>RDMA_CM_EVENT_ADDRINFO_ERROR</dt> 
<dd>Address information resolution (rdma_resolve_addrinfo) failed.</dd> 
<dt>RDMA_CM_EVENT_USER</dt> 
<dd>This allows a user-defined event to be written to the RDMA CM event channel. Event details are specified by the user and not interpreted by the librdmacm. This event is useful for a multi-threaded application to signal a thread which may be waiting on the RDMA CM event channel.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rdma_ack_cm_event/">rdma_ack_cm_event</a>(3), <a href="/docs/linux/man/3-rdma_create_event_channel/">rdma_create_event_channel</a>(3), <a href="/docs/linux/man/3-rdma_resolve_addr/">rdma_resolve_addr</a>(3), <a href="/docs/linux/man/3-rdma_resolve_route/">rdma_resolve_route</a>(3), <a href="/docs/linux/man/3-rdma_connect/">rdma_connect</a>(3), <a href="/docs/linux/man/3-rdma_listen/">rdma_listen</a>(3), <a href="/docs/linux/man/3-rdma_join_multicast/">rdma_join_multicast</a>(3), <a href="/docs/linux/man/3-rdma_destroy_id/">rdma_destroy_id</a>(3), <a href="/docs/linux/man/3-rdma_event_str/">rdma_event_str</a>(3),rdma_write_cm_event(3)</p>

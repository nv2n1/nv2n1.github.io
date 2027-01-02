---
title: "MR::IProto::Cluster::Server(3)"
name: "mr-iproto-cluster-server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-iproto-cluster-server/"
description: "MR::IProto::Cluster::Server – server"
---

<p>MR::IProto::Cluster::Server – server</p> <h2>DESCRIPTION</h2>
<p>This class is used to implement all communication with one server.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>host</dt> 
<dd>Host name or IP address.</dd> 
<dt>port</dt> 
<dd>Port number.</dd> 
<dt>weight</dt> 
<dd>Server weight.</dd> 
<dt>connect_timeout</dt> 
<dd>Timeout of connect operation.</dd> 
<dt>timeout</dt> 
<dd>Timeout of read and write operations.</dd> 
<dt>tcp_nodelay</dt> 
<dd>Enable TCP_NODELAY.</dd> 
<dt>tcp_keepalive</dt> 
<dd>Enable SO_KEEPALIVE.</dd> 
<dt>max_parallel</dt> 
<dd>Max amount of simultaneous request.</dd> 
<dt>active</dt> 
<dd>Is server used in balancing.</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>disconnect_all</dt> 
<dd>Class method used to disconnect all iproto-connections. Very useful in case of <b>fork()</b>.</dd>
</dl> <h2>PROTECTED METHODS</h2>
<dl> 
<dt>_send_started( $sync, $message, $data )</dt> 
<dd>This method is called when message is started to send.</dd> 
<dt>_recv_finished( $sync, $message, $data, $error )</dt> 
<dd>This method is called when message is received.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MR::IProto, MR::IProto::Cluster.</p>

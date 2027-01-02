---
title: "MR::IProto::Connection::Async(3)"
name: "mr-iproto-connection-async"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-iproto-connection-async/"
description: "MR::IProto::Connection::Async – async communication"
---

<p>MR::IProto::Connection::Async – async communication</p> <h2>DESCRIPTION</h2>
<p>Used to perform asynchronous communication.</p> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>send</dt> 
<dd>Enqueue message send. For list of arguments see &quot;_send&quot;.</dd> 
<dt>set_timeout( $timeout )</dt> 
<dd>Set timeout value for existing connection.</dd>
</dl> <h2>PROTECTED METHODS</h2>
<dl> 
<dt>_send( $msg, $payload, $callback, $no_reply )</dt> 
<dd>Send message to server.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MR::IProto::Connection, MR::IProto::Cluster::Server.</p>

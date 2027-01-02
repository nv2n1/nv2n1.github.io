---
title: "Message::Passing::Role::HasAConnection(3)"
name: "message-passing-role-hasaconnection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-role-hasaconnection/"
description: "Message::Passing::Role::HasAConnection – Role for components which have a connection"
---

<p>Message::Passing::Role::HasAConnection – Role for components which have a connection</p> <h2>DESCRIPTION</h2>
<p>Provides a standard -&gt;connection_manager attribute for inputs or outputs which need to make a network connection before they can send or receive messages.</p>
<p>The connection manager object is assumed to have the &quot;-&gt;subscribe_to_connect&quot; method (from Message::Passing::Role::Connection).</p> <h2>REQUIRED METHODS</h2> <h3>_build_connection_manager</h3>
<p>Will be called at BUILD (i.e. object construction) time, should return a connection manager object (i.e. an object that &quot;-&gt;subscribe_to_connect&quot; can be called on).</p> <h3>connected ($client)</h3>
<p>Called by the connection manager when a connection is made.</p>
<p>Usually used to do things like subscribe to queues..</p> <h2>OPTIONAL METHODS</h2> <h3>disconnected ($client)</h3>
<p>The client received an error or otherwise disconnected.</p> <h2>ATTRIBUTES</h2> <h3>connection_manager</h3>
<p>Holds the connection manger returned by the &quot;_build_connection_manager&quot; method.</p> <h2>WRAPPED METHODS</h2> <h3>BUILD</h3>
<p>Is wrapped to build the connection manager object.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Message::Passing::Role::ConenctionManager.</dt> 

</dl> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>See Message::Passing.</p>

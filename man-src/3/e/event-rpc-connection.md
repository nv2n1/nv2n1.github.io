---
title: "Event::RPC::Connection(3)"
name: "event-rpc-connection"
section: "3"
letter: "e"
url: "/docs/linux/man/3-event-rpc-connection/"
description: "Event::RPC::Connection – Represents a RPC connection"
---

<p>Event::RPC::Connection – Represents a RPC connection</p> <h2>SYNOPSIS</h2>
<p>Note: you never create instances of this class in your own code, it's only used internally by Event::RPC::Server. But you may request connection objects using the connection_hook of Event::RPC::Server and then having some read access on them.</p><pre><code>  my $connection = Event::RPC::Server::Connection-&gt;new (
      $rpc_server, $client_socket
  );</code></pre><p>As well you can get the currently active connection from your Event::RPC::Server object:</p><pre><code>  my $server     = Event::RPC::Server-&gt;instance;
  my $connection = $server-&gt;get_active_connection;</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class represents a connection from an Event::RPC::Client to an Event::RPC::Server instance. They live inside the server and the whole Client/Server protocol is implemented here.</p> <h2>READ ONLY ATTRIBUTES</h2>
<p>The following attributes may be read using the corresponding get_ATTRIBUTE accessors:</p>
<dl> 
<dt><b>cid</b></dt> 
<dd>The connection ID of this connection. A number which is unique for this server instance.</dd> 
<dt><b>server</b></dt> 
<dd>The Event::RPC::Server instance this connection belongs to.</dd> 
<dt><b>is_authenticated</b></dt> 
<dd>This boolean value reflects whether the connection is authenticated resp. whether the client passed correct credentials.</dd> 
<dt><b>auth_user</b></dt> 
<dd>This is the name of the user who was authenticated successfully for this connection.</dd> 
<dt><b>client_oids</b></dt> 
<dd>This is a hash reference of object id's which are in use by the client of this connection. Keys are the object ids, value is always 1. You can get the corresponding objects by using the  <pre>  $connection-&gt;get_client_object($oid)
    </pre> <p>method.</p> <p>Don't change anything in this hash, in particular don't delete or add entries. Event::RPC does all the necessary garbage collection transparently, no need to mess with that.</p> </dd>
</dl> <h2>AUTHORS</h2>
<pre>  Jörn Reder &lt;joern AT zyn.de&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2015 by Jörn Reder &lt;joern AT zyn.de&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

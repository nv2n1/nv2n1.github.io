---
title: "Message::Passing::Role::ConnectionManager(3)"
name: "message-passing-role-connectionmanager"
section: "3"
letter: "m"
url: "/docs/linux/man/3-message-passing-role-connectionmanager/"
description: "Message::Passing::Role::ConnectionManager – A simple manager for inputs and outputs that need to make network connections."
---

<p>Message::Passing::Role::ConnectionManager – A simple manager for inputs and outputs that need to make network connections.</p> <h2>DESCRIPTION</h2>
<p>This role is for components which make network connections, and need to handle the connection not starting, timeouts, disconnects etc.</p>
<p>It provides a simple abstraction for multiple other classes to be able to use the same connection manager, and a notifies</p> <h2>REQUIRED METHODS</h2> <h3>_build_connection</h3>
<p>Build and return the connection we're managing, start the connection process.</p>
<p>Your connection should use the API as documented below to achieve notification of connect and disconnect events.</p> <h2>API FOR CONNECTIONS</h2> <h3>_set_connected (1)</h3>
<p>Notify clients that the connection is now ready for use.</p> <h3>_set_connected (0)</h3>
<p>Notify clients that the connection is no longer ready for use.</p>
<p>Will cause the connection to be terminated and retried.</p> <h2>API FOR CLIENTS</h2>
<p>To use a connection manager, you should register yourself like this:</p>

<pre>    $manager-&gt;subscribe_to_connect($self);
</pre>
<p>The manager will call &quot;$self-&gt;connected($connection)&quot; and &quot;$self-&gt;disconnected()&quot; when appropriate.</p>
<p>If the manager is already connected when you subscribe, it will immediately call back into your &quot;connected&quot; method, if it is not already connected then this will happen at a later point once the connection is established.</p>
<p>See Message::Passing::Role::HasAConnection for a role to help with dealing with a connection manager.</p> <h2>ATTRIBUTES</h2> <h3>connected</h3>
<p>A Boolean indicating if the connection is currently considered fully connected</p> <h3>connection</h3>
<p>The connection object (if we are connected, or connecting currently) - can be undefined if we are during a reconnect timeout.</p> <h3>timeout</h3>
<p>Connections will be timed out and aborted after this time if they haven't successfully connected.</p>
<p>Defaults to 30s</p> <h3>reconnect_after</h3>
<p>The number of seconds to wait before starting a reconnect after a connection has timed out or been aborted.</p>
<p>Defaults to 2s</p> <h2>METHODS</h2> <h3>subscribe_to_connect ($subscriber)</h3>
<p>This is called by your Input or Output, as &quot;$self-&gt;connection_manager-&gt;subscribe_to_connect($self)&quot;.</p>
<p>This is done for you by Message::Passing::Role::HasAConnection usually..</p>
<p>This arranges to store a weak reference to your component, allowing the connection manager to call the &quot;-&gt;connect&quot; or &quot;-&gt;disconnect&quot; methods for any components registered when a connection is established or destroyed.</p>
<p>Note that if the connection manager is already connected, it will <b>immediately</b> call the &quot;-&gt;connect&quot; method.</p> <h2>SPONSORSHIP</h2>
<p>This module exists due to the wonderful people at Suretec Systems Ltd. &lt;http://www.suretecsystems.com/&gt; who sponsored its development for its VoIP division called SureVoIP &lt;http://www.surevoip.co.uk/&gt; for use with the SureVoIP API - &lt;http://www.surevoip.co.uk/support/wiki/api_documentation&gt;</p>
<p>==head1 AUTHOR, COPYRIGHT AND LICENSE</p>
<p>See Message::Passing.</p>

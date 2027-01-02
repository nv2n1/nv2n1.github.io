---
title: "MongoDB::Monitoring(3)"
name: "mongodb-monitoring"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-monitoring/"
description: "MongoDB::Monitoring – Internal event monitoring API for instrumentation"
---

<p>MongoDB::Monitoring – Internal event monitoring API for instrumentation</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>DESCRIPTION</h2>
<p>The MongoDB::MongoClient takes an optional &quot;monitoring_callback&quot; attribute, which can be used to monitor events that occur during the operation of the driver.</p>
<p>The API is very simple: given a code reference, a hashref for each event is passed to the code reference. Here is a simple example that just accumulates events in an array:</p>

<pre>    our @events;
    my $cb = sub { push @events, $_[0] };
    MongoDB-&gt;connect( $uri, { monitoring_callback =&gt; $cb } );
</pre> <h2>EVENT TYPES</h2>
<p>Every event is a hash reference, with a &quot;type&quot; field indicating the type, e.g. &quot;command_started&quot;. Each type is described below.</p> <h3>Command Monitoring</h3>
<p>These events are fired for commands directly to the wire and the response.</p>
<p><i>command_started</i></p>
<p>This event is sent just before a command is put one the wire. It will be followed by either a &quot;command_succeeded&quot; or &quot;command_failed&quot; event.</p>
<p>Fields:</p>
<ul> <li>type: &quot;command_started&quot;</li> <li>databaseName: the name of the database to which the command applies</li> <li>commandName: the name of the command being executed; for legacy operations that don't use commands, the driver will convert them to appear as if they are in command form.</li> <li>command: a hash reference representing the full command to be sent</li> <li>requestId: the request identifier sent to the server</li> <li>connectionId: address and port of the destination server</li>
</ul>
<p><i>command_succeeded</i></p>
<p>This event is sent just after a command reply is received, but only if the database reply document contains a non-false &quot;ok&quot; field. NOTE: write errors will have &quot;ok:1&quot; even though they have write errors; for writes, success indicates that the write attempt was valid, not that the write succeeded.</p>
<p>Fields:</p>
<ul> <li>type: &quot;command_succeeded&quot;</li> <li>commandName: the name of the command being executed</li> <li>durationSecs: the elapsed time in seconds since the &quot;command_started&quot; event.</li> <li>reply: a hash reference representing the full database reply</li> <li>requestId: the request identifier sent to the server</li> <li>connectionId: address and port of the destination server</li>
</ul>
<p><i>command_failed</i></p>
<p>This event is sent just after a command reply is received, but only if the database reply document contains a false &quot;ok&quot; field or if an exception occurred during send or receive operations.</p>
<p>Fields:</p>
<ul> <li>type: &quot;command_failed&quot;</li> <li>commandName: the name of the command being executed</li> <li>durationSecs: the elapsed time in seconds since the &quot;command_started&quot; event.</li> <li>failure: a string with a error message about the failure</li> <li>eval_error: if an exception occurs, this contains the value of $@ when the exception was caught</li> <li>reply: a hash reference representing the full database reply or an empty hashref if the failure is due to an exception</li> <li>requestId: the request identifier sent to the server</li> <li>connectionId: address and port of the destination server</li>
</ul> <h3>Server Discovery and Monitoring</h3>
<p>These events are fired when servers and topology are amended.</p>
<p><i>server_opening_event</i></p>
<p>This event is sent when a new server is added to the topology.</p>
<p>Fields:</p>
<ul> <li>type: &quot;server_opening_event&quot;</li> <li>topologyId: The topology refaddr</li> <li>address: address of the server</li>
</ul>
<p><i>server_closed_event</i></p>
<p>This event is sent when a server is removed from the topology.</p>
<p>Fields:</p>
<ul> <li>type: &quot;server_closed_event&quot;</li> <li>topologyId: The topology refaddr</li> <li>address: address of the server</li>
</ul>
<p><i>server_description_changed_event</i></p>
<p>This event is sent when the server description changes, but does not include changes to the RTT.</p>
<p>Fields:</p>
<ul> <li>type: &quot;server_description_changed_event&quot;</li> <li>address: address of the server</li> <li>topologyId: The topology refaddr</li> <li>previousDescription: Server Description before the change</li> <li>newDescription: Server Description after the change</li>
</ul>
<p><i>topology_opening_event</i></p>
<p>This event is sent when the topology is created.</p>
<p>Fields:</p>
<ul> <li>type: &quot;topology_opening_event&quot;</li> <li>topologyId: The topology refaddr</li>
</ul>
<p><i>topology_closed_event</i></p>
<p>This event is sent when the topology is closed.</p>
<p>Fields:</p>
<ul> <li>type: &quot;topology_closed_event&quot;</li> <li>topologyId: The topology refaddr</li>
</ul>
<p><i>topology_description_changed_event</i></p>
<p>This event is sent when the topology description changes.</p>
<p>Fields:</p>
<ul> <li>type: &quot;topology_description_changed_event&quot;</li> <li>topologyId: The topology refaddr</li> <li>previousDescription: Topology Description before the change</li> <li>newDescription: Topology Description after the change</li>
</ul>
<p><i>server_heartbeat_started_event</i></p>
<p>This event is sent before the ismaster command is sent to the server.</p>
<p>Fields:</p>
<ul> <li>type: &quot;server_heartbeat_started_event&quot;</li> <li>connectionId: address of the link to connect to</li>
</ul>
<p><i>server_heartbeat_succeeded_event</i></p>
<p>This event is sent after the reply from the ismaster command arrives from a successful reply.</p>
<p>Fields:</p>
<ul> <li>type: &quot;server_heartbeat_succeeded_event&quot;</li> <li>duration: time it took to send and receive a reply</li> <li>reply: the ismaster command reply</li> <li>connectionId: address of the server</li>
</ul>
<p><i>server_heartbeat_failed_event</i></p>
<p>This event is sent if there is a failure from the ismaster command, which returns an error string of some sort.</p>
<p>Fields:</p>
<ul> <li>type: &quot;server_heartbeat_failed_event&quot;</li> <li>duration: time it took to send and receive a reply</li> <li>failure: Returns an error string of the failure</li> <li>connectionId: address of the server</li>
</ul> <h2>REDACTION</h2>
<p>Certain commands are considered sensitive. When any of the following commands are seen in monitoring, the command body and database reply body are replaced with an empty document:</p>
<ul> <li>authenticate</li> <li>saslStart</li> <li>saslContinue</li> <li>getnonce</li> <li>createUser</li> <li>updateUser</li> <li>copydbgetnonce</li> <li>copydbsaslstart</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>

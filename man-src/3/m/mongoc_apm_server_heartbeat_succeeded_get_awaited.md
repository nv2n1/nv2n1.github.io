---
title: "mongoc_apm_server_heartbeat_succeeded_get_awaited(3)"
name: "mongoc_apm_server_heartbeat_succeeded_get_awaited"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_server_heartbeat_succeeded_get_awaited/"
description: "mongoc_apm_server_heartbeat_succeeded_get_awaited – Returns whether this event came from an awaitable hello."
---

<pre><code>bool
mongoc_apm_server_heartbeat_succeeded_get_awaited (
   const mongoc_apm_server_heartbeat_succeeded_t *event);</code></pre><p>Returns whether this event came from an awaitable hello.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_server_heartbeat_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>A bool indicating whether the heartbeat event came from an awaitable hello.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

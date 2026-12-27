---
title: "mongoc_apm_server_heartbeat_succeeded_get_context(3)"
name: "mongoc_apm_server_heartbeat_succeeded_get_context"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_server_heartbeat_succeeded_get_context/"
description: "mongoc_apm_server_heartbeat_succeeded_get_context – Returns this event's context."
---

<pre><code>void *
mongoc_apm_server_heartbeat_succeeded_get_context (
   const mongoc_apm_server_heartbeat_succeeded_t *event);</code></pre><p>Returns this event's context.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_server_heartbeat_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>The pointer passed with mongoc_client_set_apm_callbacks() or mongoc_client_pool_set_apm_callbacks().</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

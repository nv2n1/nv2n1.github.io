---
title: "mongoc_apm_command_succeeded_get_server_id(3)"
name: "mongoc_apm_command_succeeded_get_server_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_command_succeeded_get_server_id/"
description: "mongoc_apm_command_succeeded_get_server_id – Returns this event's server id."
---

<pre><code>uint32_t
mongoc_apm_command_succeeded_get_server_id (
   const mongoc_apm_command_succeeded_t *event);</code></pre><p>Returns this event's server id.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_command_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>The event's server id.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

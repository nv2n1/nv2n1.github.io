---
title: "mongoc_apm_command_succeeded_get_server_connection_id_int64(3)"
name: "mongoc_apm_command_succeeded_get_server_connection_id_int64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_command_succeeded_get_server_connection_id_int64/"
description: "mongoc_apm_command_succeeded_get_server_connection_id_int64 – Returns the server connection ID for the command."
---

<pre><code>int64_t
mongoc_apm_command_succeeded_get_server_connection_id_int64 (
  const mongoc_apm_command_succeeded_t *event);</code></pre><p>Returns the server connection ID for the command. The server connection ID is distinct from the server ID (mongoc_apm_command_succeeded_get_server_id()) and is returned by the hello or legacy hello response as "connectionId" from the server on 4.2+.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_command_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>The server connection ID as a positive integer or -1 if it is not available.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

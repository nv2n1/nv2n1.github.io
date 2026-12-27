---
title: "mongoc_apm_command_succeeded_get_database_name(3)"
name: "mongoc_apm_command_succeeded_get_database_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_command_succeeded_get_database_name/"
description: "mongoc_apm_command_succeeded_get_database_name – Returns this event's database name."
---

<pre><code>const char *
mongoc_apm_command_succeeded_get_database_name (
   const mongoc_apm_command_succeeded_t *event);</code></pre><p>Returns this event's database name. The data is only valid in the scope of the callback that receives this event; copy it if it will be accessed after the callback returns.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_command_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>A string that should not be modified or freed.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

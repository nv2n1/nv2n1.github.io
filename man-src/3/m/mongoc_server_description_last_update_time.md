---
title: "mongoc_server_description_last_update_time(3)"
name: "mongoc_server_description_last_update_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_description_last_update_time/"
description: "mongoc_server_description_last_update_time – Get the last point in time when we processed a hello for this server, or, if we have not processed any hellos since creating the description, the time the server description..."
---

<pre><code>int64_t
mongoc_server_description_last_update_time (const mongoc_server_description_t *description);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>description</b>: A mongoc_server_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the last point in time when we processed a hello for this server, or, if we have not processed any hellos since creating the description, the time the server description was initialized.</p> <h2>RETURNS</h2>
<p>The server's last update time, in microseconds.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

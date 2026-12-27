---
title: "mongoc_server_description_round_trip_time(3)"
name: "mongoc_server_description_round_trip_time"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_description_round_trip_time/"
description: "mongoc_server_description_round_trip_time – Get the server's round trip time in milliseconds."
---

<pre><code>int64_t
mongoc_server_description_round_trip_time (
   const mongoc_server_description_t *description);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>description</b>: A mongoc_server_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the server's round trip time in milliseconds. This is the client's measurement of the duration of a &quot;hello&quot; command.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

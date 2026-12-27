---
title: "mongoc_bulk_operation_get_server_id(3)"
name: "mongoc_bulk_operation_get_server_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_get_server_id/"
description: "mongoc_bulk_operation_get_server_id – Retrieves the opaque id of the server used for the operation."
---

<pre><code>uint32_t
mongoc_bulk_operation_get_server_id (const mongoc_bulk_operation_t *bulk);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>bulk</b>: A mongoc_bulk_operation_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieves the opaque id of the server used for the operation.</p>
<p>This number is zero until the driver actually uses a server in mongoc_bulk_operation_execute(). The server id is the same number as the return value of a successful mongoc_bulk_operation_execute(), so <b>mongoc_bulk_operation_get_server_id</b> is useful mainly in case mongoc_bulk_operation_execute() fails and returns zero.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---
title: "mongoc_bulk_operation_set_server_id(3)"
name: "mongoc_bulk_operation_set_server_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_set_server_id/"
description: "mongoc_bulk_operation_set_server_id – Specifies which server to use for the operation."
---

<pre><code>void
mongoc_bulk_operation_set_server_id (mongoc_bulk_operation_t *bulk, uint32_t server_id);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>server_id</b>: An opaque id identifying the server to use.</li>
</ul><h2>DESCRIPTION</h2>
<p>Specifies which server to use for the operation. This function has an effect only if called before mongoc_bulk_operation_execute().</p>
<p>Use <b>mongoc_bulk_operation_set_server_id</b> only for building a language driver that wraps the C Driver. When writing applications in C, leave the server id unset and allow the driver to choose a suitable server for the bulk operation.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

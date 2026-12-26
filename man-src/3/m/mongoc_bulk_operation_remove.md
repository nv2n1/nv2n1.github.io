---
title: "mongoc_bulk_operation_remove(3)"
name: "mongoc_bulk_operation_remove"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_remove/"
description: "mongoc_bulk_operation_remove – Remove documents as part of a bulk operation."
---

<pre><code>void
mongoc_bulk_operation_remove (mongoc_bulk_operation_t *bulk,
                              const bson_t *selector);</code></pre><p>Remove documents as part of a bulk operation. This only queues the operation. To execute it, call mongoc_bulk_operation_execute().</p><p>This function is superseded by mongoc_bulk_operation_remove_one_with_opts() and mongoc_bulk_operation_remove_many_with_opts().</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via mongoc_bulk_operation_execute().</p>
<p><b>See also:</b></p> <pre>mongoc_bulk_operation_remove_one()</pre>

<pre>mongoc_bulk_operation_remove_one_with_opts()</pre>

<pre>mongoc_bulk_operation_remove_many_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

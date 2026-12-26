---
title: "mongoc_bulk_operation_update(3)"
name: "mongoc_bulk_operation_update"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_update/"
description: "mongoc_bulk_operation_update – This function queues an update as part of a bulk operation."
---

<pre><code>void
mongoc_bulk_operation_update (mongoc_bulk_operation_t *bulk,
                              const bson_t *selector,
                              const bson_t *document,
                              bool upsert);</code></pre><p>This function queues an update as part of a bulk operation. This does not execute the operation. To execute the entirety of the bulk operation call mongoc_bulk_operation_execute().</p><p>document MUST only contain fields whose key starts with $. See the update document specification for more details.</p><p>This function is superseded by mongoc_bulk_operation_update_one_with_opts() and mongoc_bulk_operation_update_many_with_opts().</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that selects which documents to remove.</li> <li><b>document</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the update document.</li> <li><b>upsert</b>: <b>true</b> if an <b>upsert</b> should be performed.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via mongoc_bulk_operation_execute().</p>
<p><b>See also:</b></p> <pre>mongoc_bulk_operation_update_one_with_opts()</pre>

<pre>mongoc_bulk_operation_update_many_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

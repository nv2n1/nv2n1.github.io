---
title: "mongoc_bulk_operation_insert(3)"
name: "mongoc_bulk_operation_insert"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_insert/"
description: "mongoc_bulk_operation_insert – Queue an insert of a single document into a bulk operation."
---

<pre><code>void
mongoc_bulk_operation_insert (mongoc_bulk_operation_t *bulk,
                              const bson_t *document);</code></pre><p>Queue an insert of a single document into a bulk operation. The insert is not performed until mongoc_bulk_operation_execute() is called.</p><p>This function is superseded by mongoc_bulk_operation_insert_with_opts().</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>document</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via mongoc_bulk_operation_execute().</p>
<p><b>See also:</b></p> <pre>Bulk Write Operations &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

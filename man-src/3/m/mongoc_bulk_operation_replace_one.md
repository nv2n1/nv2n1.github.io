---
title: "mongoc_bulk_operation_replace_one(3)"
name: "mongoc_bulk_operation_replace_one"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_replace_one/"
description: "mongoc_bulk_operation_replace_one – Replace a single document as part of a bulk operation."
---

<pre><code>void
mongoc_bulk_operation_replace_one (mongoc_bulk_operation_t *bulk,
                                   const bson_t *selector,
                                   const bson_t *document,
                                   bool upsert);</code></pre><p>Replace a single document as part of a bulk operation. This only queues the operation. To execute it, call mongoc_bulk_operation_execute().</p><p>This function is superseded by mongoc_bulk_operation_replace_one_with_opts().</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that selects which document to remove.</li> <li><b>document</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the replacement document.</li> <li><b>upsert</b>: <b>true</b> if this should be an <b>upsert</b>.</li>
</ul><p><b>Warning:</b></p> <p><b>document</b> may not contain fields with keys containing <b>.</b> or <b>$</b>.</p><h2>ERRORS</h2>
<p>Errors are propagated via mongoc_bulk_operation_execute().</p>
<p><b>See also:</b></p> <pre>mongoc_bulk_operation_replace_one_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

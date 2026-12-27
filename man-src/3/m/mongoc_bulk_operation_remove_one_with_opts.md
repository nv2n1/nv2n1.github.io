---
title: "mongoc_bulk_operation_remove_one_with_opts(3)"
name: "mongoc_bulk_operation_remove_one_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_remove_one_with_opts/"
description: "mongoc_bulk_operation_remove_one_with_opts – Remove a single document as part of a bulk operation."
---

<pre><code>bool
mongoc_bulk_operation_remove_one_with_opts (mongoc_bulk_operation_t *bulk,
                                            const bson_t *selector,
                                            const bson_t *opts,
                                            bson_error_t *error); /* OUT */</code></pre><p>Remove a single document as part of a bulk operation. This only queues the operation. To execute it, call mongoc_bulk_operation_execute().</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that selects which document to remove.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>hint</b>: A document or string that specifies the index to use to support the query predicate.</li>
</ul><h2>ERRORS</h2>
<p>Operation errors are propagated via mongoc_bulk_operation_execute(), while argument validation errors are reported by the <b>error</b> argument.</p> <h2>RETURNS</h2>
<p>Returns true on success, and false if passed invalid arguments.</p>
<p><b>See also:</b></p> <pre>mongoc_bulk_operation_remove_one()</pre>

<pre>mongoc_bulk_operation_remove_many_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

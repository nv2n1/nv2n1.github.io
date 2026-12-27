---
title: "mongoc_bulk_operation_update_one_with_opts(3)"
name: "mongoc_bulk_operation_update_one_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_update_one_with_opts/"
description: "mongoc_bulk_operation_update_one_with_opts – This function queues an update as part of a bulk operation."
---

<pre><code>bool
mongoc_bulk_operation_update_one_with_opts (mongoc_bulk_operation_t *bulk,
                                            const bson_t *selector,
                                            const bson_t *document,
                                            const bson_t *opts,
                                            bson_error_t *error); /* OUT */</code></pre><p>This function queues an update as part of a bulk operation. It will only modify a single document on the MongoDB server. This function does not execute the operation. To execute the entirety of the bulk operation call mongoc_bulk_operation_execute().</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that selects which document to remove.</li> <li><b>document</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the update document.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; any errors that may have occurred.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>validate</b>: Construct a bitwise-or of all desired <b>bson_validate_flags_t</b> &lt;https://www.mongoc.org/libbson/current/bson_validate_flags_t.html&gt;. Set to <b>false</b> to skip client-side validation of the provided BSON documents.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>hint</b>: A document or string that specifies the index to use to support the query predicate.</li> <li><b>upsert</b>: If true, insert a document if none match <b>selector</b>.</li> <li><b>sort</b>: Specify a sort order when matching documents.</li> <li><b>arrayFilters</b>: An array of filters specifying to which array elements an update should apply.</li>
</ul><p><b>Warning:</b></p> <p><b>document</b> <i>must only</i> contain fields whose key starts with <b>$</b>. See the update document specification for more details.</p><h2>ERRORS</h2>
<p>Operation errors are propagated via mongoc_bulk_operation_execute(), while argument validation errors are reported by the <b>error</b> argument.</p> <h2>RETURNS</h2>
<p>Returns true on success, and false if there is a server or network error or if passed invalid arguments.</p>
<p><b>See also:</b></p> <pre>mongoc_bulk_operation_update_many_with_opts()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

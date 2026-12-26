---
title: "mongoc_bulk_operation_execute(3)"
name: "mongoc_bulk_operation_execute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulk_operation_execute/"
description: "mongoc_bulk_operation_execute – This function executes all operations queued into the bulk operation."
---

<pre><code>uint32_t
mongoc_bulk_operation_execute (mongoc_bulk_operation_t *bulk,
                               bson_t *reply,
                               bson_error_t *error);</code></pre><p>This function executes all operations queued into the bulk operation. Unless ordered: false was specified in the opts passed to mongoc_collection_create_bulk_operation_with_opts(), then forward progress will be stopped upon the first error.</p><p>It is only valid to call mongoc_bulk_operation_execute() once on the same mongoc_bulk_operation_t. Calling repeatedly results in error. Call mongoc_bulk_operation_destroy() to destroy bulk afterwards.</p><p>Changed in version 2.0.0: Calling mongoc_bulk_operation_execute() repeatedly results in an error.</p><p>Warning:</p><p>reply is always initialized, even upon failure. Callers must call bson_destroy() &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt; to release this potential allocation.</p><h2>PARAMETERS</h2> <ul> <li><b>bulk</b>: A mongoc_bulk_operation_t.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>On success, returns the server id used. On failure, returns 0 and sets <b>error</b>.</p>
<p>A write concern timeout or write concern error is considered a failure.</p>
<p>The <b>reply</b> document counts operations and collects error information. See Bulk Write Operations &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt; for examples.</p>
<p><b>See also:</b></p> <pre>Bulk Write Operations &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt;</pre>

<pre>mongoc_bulk_operation_get_server_id(), which gets the id of the server used even if the operation failed.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

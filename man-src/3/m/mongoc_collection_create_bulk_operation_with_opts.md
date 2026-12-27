---
title: "mongoc_collection_create_bulk_operation_with_opts(3)"
name: "mongoc_collection_create_bulk_operation_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_create_bulk_operation_with_opts/"
description: "mongoc_collection_create_bulk_operation_with_opts – This function shall begin a new bulk operation."
---

<pre><code>mongoc_bulk_operation_t *
mongoc_collection_create_bulk_operation_with_opts (
   mongoc_collection_t *collection,
   const bson_t *opts);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>collection</b>: A mongoc_collection_t.</dd>
</dl><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>ordered</b>: set to <b>false</b> to attempt to insert all documents, continuing after errors.</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>let</b>: A BSON document consisting of any number of parameter names, each followed by definitions of constants in the MQL Aggregate Expression language.</li> <li><b>comment</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the comment to attach to this command. The comment will appear in log messages, profiler output, and currentOp output. Requires MongoDB 4.4 or later.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function shall begin a new bulk operation. After creating this you may call various functions such as mongoc_bulk_operation_update(), mongoc_bulk_operation_insert() and others.</p>
<p>After calling mongoc_bulk_operation_execute() the commands will be executed in as large as batches as reasonable by the client.</p> <h2>ERRORS</h2>
<p>Errors are propagated when executing the bulk operation.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_bulk_operation_t that should be freed with mongoc_bulk_operation_destroy() when no longer in use.</p>
<p><b>Warning:</b></p> <p>Failure to handle the result of this function is a programming error.</p><p><b>See also:</b></p> <pre>Bulk Write Operations &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt;</pre>

<pre>mongoc_bulk_operation_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

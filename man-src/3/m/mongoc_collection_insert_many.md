---
title: "mongoc_collection_insert_many(3)"
name: "mongoc_collection_insert_many"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_insert_many/"
description: "mongoc_collection_insert_many – Insert documents into collection."
---

<pre><code>bool
mongoc_collection_insert_many (mongoc_collection_t *collection,
                               const bson_t **documents,
                               size_t n_documents,
                               const bson_t *opts,
                               bson_t *reply,
                               bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>documents</b>: An array of pointers to <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li> <li><b>n_documents</b>: The length of <b>documents</b>.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>validate</b>: Construct a bitwise-or of all desired <b>bson_validate_flags_t</b> &lt;https://www.mongoc.org/libbson/current/bson_validate_flags_t.html&gt;. Set to <b>false</b> to skip client-side validation of the provided BSON documents.</li> <li><b>comment</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the comment to attach to this command. The comment will appear in log messages, profiler output, and currentOp output. Requires MongoDB 4.4 or later.</li> <li><b>ordered</b>: set to <b>false</b> to attempt to insert all documents, continuing after errors.</li> <li><b>bypassDocumentValidation</b>: Set to <b>true</b> to skip server-side schema validation of the provided BSON documents.</li>
</ul><h2>DESCRIPTION</h2>
<p>Insert <b>documents</b> into <b>collection</b>.</p>
<p>To insert a single document, see mongoc_collection_insert_one().</p>
<p>For any document that does not have an &quot;_id&quot; field, a <b>bson_oid_t</b> &lt;https://www.mongoc.org/libbson/current/bson_oid_t.html&gt; will be generated locally and added to the document. If you must know the inserted document's <b>_id</b>, generate it in your code and include it in the <b>document</b>. The <b>_id</b> you generate can be a <b>bson_oid_t</b> &lt;https://www.mongoc.org/libbson/current/bson_oid_t.html&gt; or any other non-array BSON type.</p>
<p>If you pass a non-NULL <b>reply</b>, it is filled out with an &quot;insertedCount&quot; field. If there is a server error then <b>reply</b> may contain a &quot;writeErrors&quot; array and/or a &quot;writeConcernErrors&quot; array (see Bulk Write Operations &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt; for examples). The reply must be freed with <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>A write concern timeout or write concern error is considered a failure.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

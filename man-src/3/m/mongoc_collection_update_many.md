---
title: "mongoc_collection_update_many(3)"
name: "mongoc_collection_update_many"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_update_many/"
description: "mongoc_collection_update_many – This function updates all documents in collection that match selector."
---

<pre><code>bool
mongoc_collection_update_many (mongoc_collection_t *collection,
                               const bson_t *selector,
                               const bson_t *update,
                               const bson_t *opts,
                               bson_t *reply,
                               bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to match documents for updating.</li> <li><b>update</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the update to perform. If updating with a pipeline, a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; array.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>validate</b>: Construct a bitwise-or of all desired <b>bson_validate_flags_t</b> &lt;https://www.mongoc.org/libbson/current/bson_validate_flags_t.html&gt;. Set to <b>false</b> to skip client-side validation of the provided BSON documents.</li> <li><b>comment</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the comment to attach to this command. The comment will appear in log messages, profiler output, and currentOp output. Requires MongoDB 4.4 or later.</li> <li><b>bypassDocumentValidation</b>: Set to <b>true</b> to skip server-side schema validation of the provided BSON documents.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>hint</b>: A document or string that specifies the index to use to support the query predicate.</li> <li><b>upsert</b>: When true, creates a new document if no document matches the query.</li> <li><b>let</b>: A BSON document consisting of any number of parameter names, each followed by definitions of constants in the MQL Aggregate Expression language.</li> <li><b>arrayFilters</b>: An array of filters specifying to which array elements an update should apply.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function updates all documents in <b>collection</b> that match <b>selector</b>.</p>
<p>To update at most one document see mongoc_collection_update_one().</p>
<p>If you pass a non-NULL <b>reply</b>, it is filled out with fields <b>matchedCount</b>, <b>modifiedCount</b>, and optionally <b>upsertedId</b> if applicable. If there is a server error then <b>reply</b> contains either a &quot;writeErrors&quot; array with one subdocument or a &quot;writeConcernErrors&quot; array. The reply must be freed with <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>A write concern timeout or write concern error is considered a failure.</p>
<p><b>See also:</b></p> <pre>MongoDB update command documentation &lt;https://www.mongodb.com/docs/manual/reference/command/update/&gt; for more information on the update options.</pre>

<pre>mongoc_collection_update_one()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---
title: "mongoc_collection_create_indexes_with_opts(3)"
name: "mongoc_collection_create_indexes_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_create_indexes_with_opts/"
description: "mongoc_collection_create_indexes_with_opts – This function wraps around the createIndexes <https://www.mongodb.com/docs/manual/reference/command/createIndexes/> command."
---

<pre><code>typedef struct _mongoc_index_model_t mongoc_index_model_t;
mongoc_index_model_t *
mongoc_index_model_new (const bson_t *keys, const bson_t *opts);
void mongoc_index_model_destroy (mongoc_index_model_t *model);
bool
mongoc_collection_create_indexes_with_opts (mongoc_collection_t *collection,
                                            mongoc_index_model_t **models,
                                            size_t n_models,
                                            const bson_t *opts,
                                            bson_t *reply,
                                            bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>models</b>: An array of <b>mongoc_index_model_t *</b>.</li> <li><b>n_models</b>: The number of <b>models</b>.</li> <li><b>opts</b>: Optional options.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li>
</ul><p>Additional options passed in <b>opts</b> are appended to the <b>createIndexes</b> command. See the MongoDB Manual for createIndexes &lt;https://www.mongodb.com/docs/manual/reference/command/createIndexes/&gt; for all supported options.</p>
<p>If no write concern is provided in <b>opts</b>, the collection's write concern is used.</p> <h3>mongoc_index_model_t</h3>
<p>Each <b>mongoc_index_model_t</b> represents an index to create. <b>mongoc_index_model_new</b> includes:</p> <ul> <li><b>keys</b> Expected to match the form of the <b>key</b> field in the createIndexes &lt;https://www.mongodb.com/docs/manual/reference/command/createIndexes/&gt; command.</li> <li><b>opts</b> Optional index options appended as a sibling to the <b>key</b> field in the createIndexes &lt;https://www.mongodb.com/docs/manual/reference/command/createIndexes/&gt; command.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function wraps around the createIndexes &lt;https://www.mongodb.com/docs/manual/reference/command/createIndexes/&gt; command.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p><b>See also:</b></p> <pre>Manage Collection Indexes &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/manage-collection-indexes/&gt;.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

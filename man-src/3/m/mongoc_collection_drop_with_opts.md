---
title: "mongoc_collection_drop_with_opts(3)"
name: "mongoc_collection_drop_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_drop_with_opts/"
description: "mongoc_collection_drop_with_opts – This function requests that a collection be dropped, including all indexes associated with the collection."
---

<pre><code>bool
mongoc_collection_drop_with_opts (mongoc_collection_t *collection,
                                  bson_t *opts,
                                  bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function requests that a <b>collection</b> be dropped, including all indexes associated with the <b>collection</b>.</p>
<p>If no write concern is provided in <b>opts</b>, the collection's write concern is used.</p>
<p>If the collection does not exist, the server responds with an &quot;ns not found&quot; error. It is safe to ignore this error; set the Error API Version to 2 and ignore server error code 26:</p> 
<pre>mongoc_client_t *client;
mongoc_collection_t *collection;
bson_error_t error;
bool r;
client = mongoc_client_new (NULL);
mongoc_client_set_error_api (client, 2);
collection = mongoc_client_get_collection (client, &quot;db&quot;, &quot;collection&quot;);
r = mongoc_collection_drop_with_opts (collection, NULL /* opts */, &amp;error);
if (r) {
   printf (&quot;Dropped.\n&quot;);
} else {
   printf (&quot;Error message: %s\n&quot;, error.message);
   if (error.domain == MONGOC_ERROR_SERVER &amp;&amp; error.code == 26) {
      printf (&quot;Ignoring 'ns not found' error\n&quot;);
   } else {
      fprintf (stderr, &quot;Unrecognized error!\n&quot;);
   }
}
mongoc_collection_destroy (collection);
mongoc_client_destroy (client);
</pre>
<p>In MongoDB 3.0 and older, the &quot;ns not found&quot; error code is the generic MONGOC_ERROR_QUERY_FAILURE; in this case check whether the error message is equal to the string &quot;ns not found&quot;.</p>
<p>The <b>encryptedFields</b> document in <b>opts</b> may be used to drop a collection for Queryable Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption/#std-label-c-queryable-encryption/&gt;. If <b>encryptedFields</b> is specified, the &quot;ns not found&quot; error is not returned.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns true if the collection was successfully dropped. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

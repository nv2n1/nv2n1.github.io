---
title: "mongoc_client_get_database_names_with_opts(3)"
name: "mongoc_client_get_database_names_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_database_names_with_opts/"
description: "mongoc_client_get_database_names_with_opts – This function queries the MongoDB server for a list of known databases."
---

<pre><code>char **
mongoc_client_get_database_names_with_opts (mongoc_client_t *client,
                                            const bson_t *opts,
                                            bson_error_t *error);</code></pre><p>This function queries the MongoDB server for a list of known databases.</p><p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If retryreads is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing additional options.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>client</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li>
</ul><p>For a list of all options, see the MongoDB Manual entry on the listDatabases command &lt;https://www.mongodb.com/docs/manual/reference/command/listDatabases/&gt;.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>A <b>NULL</b> terminated vector of <b>NULL-byte</b> terminated strings. The result should be freed with <b>bson_strfreev()</b> &lt;https://www.mongoc.org/libbson/current/bson_strfreev.html&gt;.</p>
<p><b>NULL</b> is returned upon failure and <b>error</b> is set.</p> <h2>EXAMPLES</h2> 
<pre>{
   bson_error_t error;
   char **strv;
   unsigned i;
   if ((strv = mongoc_client_get_database_names_with_opts (client, NULL, &amp;error))) {
      for (i = 0; strv[i]; i++)
         printf (&quot;%s\n&quot;, strv[i]);
      bson_strfreev (strv);
   } else {
      fprintf (stderr, &quot;Command failed: %s\n&quot;, error.message);
   }
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

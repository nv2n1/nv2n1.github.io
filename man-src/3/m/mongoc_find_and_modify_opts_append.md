---
title: "mongoc_find_and_modify_opts_append(3)"
name: "mongoc_find_and_modify_opts_append"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_append/"
description: "mongoc_find_and_modify_opts_append – Adds arbitrary options to the findAndModify command <https://www.mongodb.com/docs/manual/reference/command/findAndModify/>."
---

<pre><code>bool
mongoc_find_and_modify_opts_append (mongoc_find_and_modify_opts_t *opts,
                                    const bson_t *extra);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_find_and_modify_opts_t.</li> <li><b>extra</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; with fields and values to append directly to the findAndModify command &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/&gt; sent to the server.</li>
</ul><h2>DESCRIPTION</h2>
<p>Adds arbitrary options to the findAndModify command &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/&gt;.</p>
<p><b>extra</b> does not have to remain valid after calling this function.</p>
<p><b>extra</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>collection</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>hint</b>: A document or string that specifies the index to use to support the query predicate.</li> <li><b>let</b>: A BSON document consisting of any number of parameter names, each followed by definitions of constants in the MQL Aggregate Expression language.</li> <li><b>comment</b>: A <b>bson_value_t</b> &lt;https://www.mongoc.org/libbson/current/bson_value_t.html&gt; specifying the comment to attach to this command. The comment will appear in log messages, profiler output, and currentOp output. Requires MongoDB 4.4 or later.</li>
</ul><h2>RETURNS</h2>
<p>Returns true on success. If any arguments are invalid, returns false and logs an error.</p> <h2>APPENDING OPTIONS TO FINDANDMODIFY</h2>
<p>opts.c</p> 
<pre>void
fam_opts(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t reply;
   bson_t *update;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   mongoc_write_concern_t *wc;
   bson_t extra = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic, the striker */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;profession&quot;, &quot;Football player&quot;);
   /* Bump his age */
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;age&quot;, BCON_INT32(1), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   /* Abort if the operation takes too long. */
   mongoc_find_and_modify_opts_set_max_time_ms(opts, 100);
   /* Set write concern w: 2 */
   wc = mongoc_write_concern_new();
   mongoc_write_concern_set_w(wc, 2);
   mongoc_write_concern_append(wc, &amp;extra);
   /* Some future findAndModify option the driver doesn't support conveniently
    */
   BSON_APPEND_INT32(&amp;extra, &quot;futureOption&quot;, 42);
   mongoc_find_and_modify_opts_append(opts, &amp;extra);
   success = mongoc_collection_find_and_modify_with_opts(collection, &amp;query, opts, &amp;reply, &amp;error);
   if (success) {
      char *str;
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;%s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
   }
   bson_destroy(&amp;reply);
   bson_destroy(&amp;extra);
   bson_destroy(update);
   bson_destroy(&amp;query);
   mongoc_write_concern_destroy(wc);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

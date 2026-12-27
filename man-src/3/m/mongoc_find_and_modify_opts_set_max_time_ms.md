---
title: "mongoc_find_and_modify_opts_set_max_time_ms(3)"
name: "mongoc_find_and_modify_opts_set_max_time_ms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_set_max_time_ms/"
description: "mongoc_find_and_modify_opts_set_max_time_ms – Adds a maxTimeMS argument to the builder."
---

<pre><code>bool
mongoc_find_and_modify_opts_set_max_time_ms (
   mongoc_find_and_modify_opts_t *opts, uint32_t max_time_ms);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_find_and_modify_opts_t.</li> <li><b>max_time_ms</b>: The maximum server-side execution time permitted, in milliseconds, or 0 to specify no maximum time (the default setting).</li>
</ul><h2>DESCRIPTION</h2>
<p>Adds a maxTimeMS argument to the builder.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if it successfully added the option to the builder, otherwise <b>false</b> and logs an error.</p>
<p>Note: although <b>max_time_ms</b> is a uint32_t, it is possible to set it as a uint64_t through the options arguments in some cursor returning functions like mongoc_collection_find_with_opts().</p> <h2>SETTING MAXTIMEMS</h2>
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

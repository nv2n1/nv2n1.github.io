---
title: "mongoc_find_and_modify_opts_set_update(3)"
name: "mongoc_find_and_modify_opts_set_update"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_set_update/"
description: "mongoc_find_and_modify_opts_set_update – Adds update argument to the builder."
---

<pre><code>bool
mongoc_find_and_modify_opts_set_update (mongoc_find_and_modify_opts_t *opts,
                                        const bson_t *update);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_find_and_modify_opts_t.</li> <li><b>update</b>: The <b>update</b> document is the same format as the <b>update</b> document passed to mongoc_collection_update().</li>
</ul><h2>DESCRIPTION</h2>
<p>Adds update argument to the builder.</p>
<p><b>update</b> does not have to remain valid after calling this function.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if it successfully added the option to the builder, otherwise <b>false</b>.</p> <h2>SETTING UPDATE</h2>
<p>update.c</p> 
<pre>void
fam_update(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t *update;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   /* Make him a book author */
   update = BCON_NEW(&quot;$set&quot;, &quot;{&quot;, &quot;author&quot;, BCON_BOOL(true), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   /* Note that the document returned is the _previous_ version of the document
    * To fetch the modified new version, use
    * mongoc_find_and_modify_opts_set_flags (opts,
    * MONGOC_FIND_AND_MODIFY_RETURN_NEW);
    */
   mongoc_find_and_modify_opts_set_update(opts, update);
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
   bson_destroy(update);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>Outputs:</p> 
<pre>{
   &quot;lastErrorObject&quot; : {&quot;updatedExisting&quot; : true, &quot;n&quot; : 1},
                       &quot;value&quot; : {
                          &quot;_id&quot; : {&quot;$oid&quot; : &quot;56562a99d13e6d86239c7b00&quot;},
                          &quot;age&quot; : 35,
                          &quot;firstname&quot; : &quot;Zlatan&quot;,
                          &quot;goals&quot; : 342,
                          &quot;lastname&quot; : &quot;Ibrahimovic&quot;,
                          &quot;profession&quot; : &quot;Football player&quot;,
                          &quot;position&quot; : &quot;striker&quot;
                       },
                                 &quot;ok&quot; : 1
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

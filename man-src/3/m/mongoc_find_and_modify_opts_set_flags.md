---
title: "mongoc_find_and_modify_opts_set_flags(3)"
name: "mongoc_find_and_modify_opts_set_flags"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_set_flags/"
description: "mongoc_find_and_modify_opts_set_flags – Adds one or more flags to the builder."
---

<pre><code>bool
mongoc_find_and_modify_opts_set_flags (
   mongoc_find_and_modify_opts_t *opts,
   const mongoc_find_and_modify_flags_t flags);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_find_and_modify_opts_t.</li> <li><b>flags</b>: .</li>
</ul><h2>DESCRIPTION</h2>
<p>Adds one or more flags to the builder.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_FIND_AND_MODIFY_NONE</td> <td>Default. Doesn't add anything to the builder.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_FIND_AND_MODIFY_REMOVE</td> <td>Will instruct find_and_modify to remove the matching document.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">MONGOC_FIND_AND_MODIFY_UPSERT</td> <td>Update the matching document or, if no document matches, insert the document.</td> </tr> <tr> <td style="border-right-style: solid;">MONGOC_FIND_AND_MODIFY_RETURN_NEW</td> <td>Return the resulting document.</td> </tr>
</table> <h2>RETURNS</h2>
<p>Returns Returns <b>true</b> if it successfully added the option to the builder, otherwise <b>false</b> and logs an error.</p> <h2>SETTING FLAGS</h2>
<p>flags.c</p> 
<pre>void
fam_flags(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bson_t *update;
   bool success;
   /* Find Zlatan Ibrahimovic, the striker */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;profession&quot;, &quot;Football player&quot;);
   BSON_APPEND_INT32(&amp;query, &quot;age&quot;, 34);
   BSON_APPEND_INT32(&amp;query, &quot;goals&quot;, (16 + 35 + 23 + 57 + 16 + 14 + 28 + 84) + (1 + 6 + 62));
   /* Add his football position */
   update = BCON_NEW(&quot;$set&quot;, &quot;{&quot;, &quot;position&quot;, BCON_UTF8(&quot;striker&quot;), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   /* Create the document if it didn't exist, and return the updated document */
   mongoc_find_and_modify_opts_set_flags(opts, MONGOC_FIND_AND_MODIFY_UPSERT | MONGOC_FIND_AND_MODIFY_RETURN_NEW);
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
   &quot;lastErrorObject&quot; : {
      &quot;updatedExisting&quot; : false,
      &quot;n&quot; : 1,
      &quot;upserted&quot; : {&quot;$oid&quot; : &quot;56562a99d13e6d86239c7b00&quot;}
   },
                       &quot;value&quot; : {
                          &quot;_id&quot; : {&quot;$oid&quot; : &quot;56562a99d13e6d86239c7b00&quot;},
                          &quot;age&quot; : 34,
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

---
title: "mongoc_find_and_modify_opts_set_fields(3)"
name: "mongoc_find_and_modify_opts_set_fields"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_set_fields/"
description: "mongoc_find_and_modify_opts_set_fields – Adds fields argument to the builder."
---

<pre><code>bool
mongoc_find_and_modify_opts_set_fields (mongoc_find_and_modify_opts_t *opts,
                                        const bson_t *fields);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_find_and_modify_opts_t.</li> <li><b>fields</b>: A subset of fields to return. Choose which fields to include by appending <b>{fieldname: 1}</b> for each fieldname, or excluding it with <b>{fieldname: 0}</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Adds fields argument to the builder.</p>
<p><b>fields</b> does not have to remain valid after calling this function.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if it successfully added the option to the builder, otherwise <b>false</b>.</p> <h2>SETTING FIELDS</h2>
<p>fields.c</p> 
<pre>void
fam_fields(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t fields = BSON_INITIALIZER;
   bson_t *update;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic */
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   /* Return his goal tally */
   BSON_APPEND_INT32(&amp;fields, &quot;goals&quot;, 1);
   /* Bump his goal tally */
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;goals&quot;, BCON_INT32(1), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   mongoc_find_and_modify_opts_set_fields(opts, &amp;fields);
   /* Return the new tally */
   mongoc_find_and_modify_opts_set_flags(opts, MONGOC_FIND_AND_MODIFY_RETURN_NEW);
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
   bson_destroy(&amp;fields);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
<p>Outputs:</p> 
<pre>{
   &quot;lastErrorObject&quot;
      : {&quot;updatedExisting&quot; : true, &quot;n&quot; : 1},
        &quot;value&quot;
        : {&quot;_id&quot; : {&quot;$oid&quot; : &quot;56562a99d13e6d86239c7b00&quot;}, &quot;goals&quot; : 343},
          &quot;ok&quot; : 1
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

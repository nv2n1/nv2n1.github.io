---
title: "mongoc_find_and_modify_opts_t(3)"
name: "mongoc_find_and_modify_opts_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_find_and_modify_opts_t/"
description: "find_and_modify abstraction"
---

<p>find_and_modify abstraction</p> <h2>SYNOPSIS</h2>
<p>mongoc_find_and_modify_opts_t is a builder interface to construct the findAndModify command &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/&gt;.</p><p>It was created to be able to accommodate new arguments to the findAndModify command &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/&gt;.</p><p>As of MongoDB 3.2, the mongoc_write_concern_t specified on the mongoc_collection_t will be used, if any.</p><h2>EXAMPLE</h2>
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
<p>bypass.c</p> 
<pre>void
fam_bypass(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t reply;
   bson_t *update;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find Zlatan Ibrahimovic, the striker */
   BSON_APPEND_UTF8(&amp;query, &quot;firstname&quot;, &quot;Zlatan&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   BSON_APPEND_UTF8(&amp;query, &quot;profession&quot;, &quot;Football player&quot;);
   /* Bump his age */
   update = BCON_NEW(&quot;$inc&quot;, &quot;{&quot;, &quot;age&quot;, BCON_INT32(1), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   /* He can still play, even though he is pretty old. */
   mongoc_find_and_modify_opts_set_bypass_document_validation(opts, true);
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
<p>sort.c</p> 
<pre>void
fam_sort(mongoc_collection_t *collection)
{
   mongoc_find_and_modify_opts_t *opts;
   bson_t *update;
   bson_t sort = BSON_INITIALIZER;
   bson_t reply;
   bson_error_t error;
   bson_t query = BSON_INITIALIZER;
   bool success;
   /* Find all users with the lastname Ibrahimovic */
   BSON_APPEND_UTF8(&amp;query, &quot;lastname&quot;, &quot;Ibrahimovic&quot;);
   /* Sort by age (descending) */
   BSON_APPEND_INT32(&amp;sort, &quot;age&quot;, -1);
   /* Bump his goal tally */
   update = BCON_NEW(&quot;$set&quot;, &quot;{&quot;, &quot;oldest&quot;, BCON_BOOL(true), &quot;}&quot;);
   opts = mongoc_find_and_modify_opts_new();
   mongoc_find_and_modify_opts_set_update(opts, update);
   mongoc_find_and_modify_opts_set_sort(opts, &amp;sort);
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
   bson_destroy(&amp;sort);
   bson_destroy(&amp;query);
   mongoc_find_and_modify_opts_destroy(opts);
}
</pre>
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
<p>fam.c</p> 
<pre>int
main(void)
{
   mongoc_collection_t *collection;
   mongoc_database_t *database;
   mongoc_client_t *client;
   const char *uri_string = &quot;mongodb://localhost:27017/admin?appname=find-and-modify-opts-example&quot;;
   mongoc_uri_t *uri;
   bson_error_t error;
   bson_t *options;
   mongoc_init();
   uri = mongoc_uri_new_with_error(uri_string, &amp;error);
   if (!uri) {
      fprintf(stderr,
              &quot;failed to parse URI:\n&quot;
              &quot;error message: %s\n&quot;,
              error.message);
      return EXIT_FAILURE;
   }
   client = mongoc_client_new_from_uri(uri);
   if (!client) {
      return EXIT_FAILURE;
   }
   mongoc_client_set_error_api(client, 2);
   database = mongoc_client_get_database(client, &quot;databaseName&quot;);
   options = BCON_NEW(&quot;validator&quot;,
                      &quot;{&quot;,
                      &quot;age&quot;,
                      &quot;{&quot;,
                      &quot;$lte&quot;,
                      BCON_INT32(34),
                      &quot;}&quot;,
                      &quot;}&quot;,
                      &quot;validationAction&quot;,
                      BCON_UTF8(&quot;error&quot;),
                      &quot;validationLevel&quot;,
                      BCON_UTF8(&quot;moderate&quot;));
   collection = mongoc_database_create_collection(database, &quot;collectionName&quot;, options, &amp;error);
   if (!collection) {
      fprintf(stderr, &quot;Got error: \&quot;%s\&quot; on line %d\n&quot;, error.message, (int)(__LINE__));
      return EXIT_FAILURE;
   }
   fam_flags(collection);
   fam_bypass(collection);
   fam_update(collection);
   fam_fields(collection);
   fam_opts(collection);
   fam_sort(collection);
   mongoc_collection_drop(collection, NULL);
   bson_destroy(options);
   mongoc_uri_destroy(uri);
   mongoc_database_destroy(database);
   mongoc_collection_destroy(collection);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<p>Outputs:</p> 
<pre>{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: false,
        &quot;n&quot;: 1,
        &quot;upserted&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        }
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 34,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 342,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 34,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 342,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 35,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 342,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;goals&quot;: 343
    },
    &quot;ok&quot;: 1
}
{
    &quot;lastErrorObject&quot;: {
        &quot;updatedExisting&quot;: true,
        &quot;n&quot;: 1
    },
    &quot;value&quot;: {
        &quot;_id&quot;: {
            &quot;$oid&quot;: &quot;56562a99d13e6d86239c7b00&quot;
        },
        &quot;age&quot;: 35,
        &quot;firstname&quot;: &quot;Zlatan&quot;,
        &quot;goals&quot;: 343,
        &quot;lastname&quot;: &quot;Ibrahimovic&quot;,
        &quot;profession&quot;: &quot;Football player&quot;,
        &quot;position&quot;: &quot;striker&quot;,
        &quot;author&quot;: true
    },
    &quot;ok&quot;: 1
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

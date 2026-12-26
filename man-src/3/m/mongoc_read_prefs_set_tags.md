---
title: "mongoc_read_prefs_set_tags(3)"
name: "mongoc_read_prefs_set_tags"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_set_tags/"
description: "mongoc_read_prefs_set_tags – Sets the tags to be used for the read preference."
---

<pre><code>void
mongoc_read_prefs_set_tags (mongoc_read_prefs_t *read_prefs,
                            const bson_t *tags);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li> <li><b>tags</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the tags to be used for the read preference. Only mongod instances matching these tags will be suitable for handling the request.</p> <h2>EXAMPLES</h2> 
<pre>#include &lt;mongoc/mongoc.h&gt;
static void
run_query_with_read_prefs_tags (mongoc_collection_t *collection)
{
   char *str;
   const bson_t *doc;
   bson_t filter = BSON_INITIALIZER;
   bson_error_t error;
   mongoc_cursor_t *cursor;
   mongoc_read_prefs_t *read_prefs;
   /*  Create a tagset representing
    *  [
    *    {&quot;dc&quot;: &quot;ny&quot;, &quot;rack&quot;: &quot;1&quot; }, // Any node in rack1 in the ny datacenter
    *    {&quot;dc&quot;: &quot;ny&quot;, &quot;rack&quot;: &quot;2&quot; }, // Any node in rack2 in the ny datacenter
    *    {&quot;dc&quot;: &quot;ny&quot; },              // Any node in the ny datacenter
    *    {}                          // If all else fails, just any available node
    * ]
    */
   bson_t *tags = BCON_NEW (
      &quot;0&quot;, &quot;{&quot;, &quot;dc&quot;, BCON_UTF8(&quot;ny&quot;), &quot;rack&quot;, BCON_UTF8(&quot;1&quot;), &quot;}&quot;,
      &quot;1&quot;, &quot;{&quot;, &quot;dc&quot;, BCON_UTF8(&quot;ny&quot;), &quot;rack&quot;, BCON_UTF8(&quot;2&quot;), &quot;}&quot;,
      &quot;2&quot;, &quot;{&quot;, &quot;dc&quot;, BCON_UTF8(&quot;ny&quot;), &quot;}&quot;,
      &quot;3&quot;, &quot;{&quot;, &quot;}&quot;
   );
   read_prefs = mongoc_read_prefs_new (MONGOC_READ_SECONDARY);
   mongoc_read_prefs_set_tags (read_prefs, tags);
   bson_destroy (tags);
   cursor =
      mongoc_collection_find_with_opts (collection, &amp;filter, NULL, read_prefs);
   while (mongoc_cursor_next (cursor, &amp;doc)) {
      str = bson_as_canonical_extended_json (doc, NULL);
      printf (&quot;%s\n&quot;, str);
      bson_free (str);
   }
   if (mongoc_cursor_error (cursor, &amp;error)) {
      fprintf (stderr, &quot;Cursor error: %s\n&quot;, error.message);
   }
   mongoc_cursor_destroy (cursor);
   mongoc_read_prefs_destroy (read_prefs);
   bson_destroy (doc);
}
int main (void)
{
   mongoc_client_t *client;
   mongoc_collection_t *collection;
   mongoc_init ();
   client =
      mongoc_client_new (&quot;mongodb://localhost/?appname=rp_tags&amp;replicaSet=foo&quot;);
   mongoc_client_set_error_api (client, 2);
   collection = mongoc_client_get_collection (client, &quot;dbname&quot;, &quot;collname&quot;);
   run_query_with_read_prefs_tags (collection);
   mongoc_collection_destroy (collection);
   mongoc_client_destroy (client);
   mongoc_cleanup();
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

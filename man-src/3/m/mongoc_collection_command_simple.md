---
title: "mongoc_collection_command_simple(3)"
name: "mongoc_collection_command_simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_command_simple/"
description: "mongoc_collection_command_simple – The collection's read preference, read concern, and write concern are not applied to the command."
---

<pre><code>bool
mongoc_collection_command_simple (mongoc_collection_t *collection,
                                  const bson_t *command,
                                  const mongoc_read_prefs_t *read_prefs,
                                  bson_t *reply,
                                  bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>command</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the command to execute.</li> <li><b>read_prefs</b>: An optional mongoc_read_prefs_t. Otherwise, the command uses mode <b>MONGOC_READ_PRIMARY</b>.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>The collection's read preference, read concern, and write concern are not applied to the command. The parameter <b>reply</b> is initialized even upon failure to simplify memory management.</p>
<p>This function tries to unwrap an embedded error in the command when possible. The unwrapped error will be propagated via the <b>error</b> parameter. Additionally, the result document is set in <b>reply</b>.</p>
<p>This function is not considered a retryable read operation.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>This function does not check the server response for a write concern error or write concern timeout.</p> <h2>EXAMPLE</h2>
<p>The following is an example of executing the <b>ping</b> command.</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
static void
do_ping(mongoc_collection_t *collection)
{
   bson_error_t error;
   bson_t *cmd;
   bson_t reply;
   char *str;
   cmd = BCON_NEW(&quot;ping&quot;, BCON_INT32(1));
   if (mongoc_collection_command_simple(collection, cmd, NULL, &amp;reply, &amp;error)) {
      str = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;Got reply: %s\n&quot;, str);
      bson_free(str);
   } else {
      fprintf(stderr, &quot;Got error: %s\n&quot;, error.message);
   }
   bson_destroy(&amp;reply);
   bson_destroy(cmd);
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---
title: "mongoc_client_write_command_with_opts(3)"
name: "mongoc_client_write_command_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_write_command_with_opts/"
description: "mongoc_client_write_command_with_opts – Execute a command on the server, applying logic that is specific to commands that write, and taking the MongoDB server version into account."
---

<pre><code>bool
mongoc_client_write_command_with_opts (mongoc_client_t *client,
                                       const char *db_name,
                                       const bson_t *command,
                                       const bson_t *opts,
                                       bson_t *reply,
                                       bson_error_t *error);</code></pre><p>Execute a command on the server, applying logic that is specific to commands that write, and taking the MongoDB server version into account. To send a raw command to the server without any of this logic, use mongoc_client_command_simple().</p><p>Use this function for commands that write such as "drop" or "createRole" (but not for "insert", "update", or "delete", see Basic Write Operations). Write concern and collation can be overridden by various sources. In a transaction, read concern and write concern are prohibited in opts. The highest-priority sources for these options are listed first in the following table. The write concern is omitted for MongoDB before 3.4.</p><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Write Concern</td> <td>Collation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>opts</b></td> <td><b>opts</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Transaction</td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><b>client</b></td> <td></td> </tr>
</table><p>See the example for transactions and for the "distinct" command with opts.</p><p>reply is always initialized, and must be freed with bson_destroy() &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>db_name</b>: The name of the database to run the command on.</li> <li><b>command</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the command specification.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing additional options.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>client</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li>
</ul><p>Consult the MongoDB Manual entry on Database Commands &lt;https://www.mongodb.com/docs/manual/reference/command/&gt; for each command's arguments.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>A write concern timeout or write concern error is considered a failure.</p> <h2>BASIC WRITE OPERATIONS</h2>
<p>Do not use this function to call the basic write commands &quot;insert&quot;, &quot;update&quot;, and &quot;delete&quot;. Those commands require special logic not implemented in <b>mongoc_client_write_command_with_opts</b>. For basic write operations use CRUD functions such as mongoc_collection_insert_one() and the others described in the CRUD tutorial &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/tutorial/#basic-crud-operations&gt;, or use the Bulk API &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/&gt;.</p> <h2>EXAMPLE</h2>
<p>example-command-with-opts.c</p> 
<pre>/*
Demonstrates how to prepare options for mongoc_client_read_command_with_opts and
mongoc_client_write_command_with_opts. First it calls &quot;cloneCollectionAsCapped&quot;
command with &quot;writeConcern&quot; option, then &quot;distinct&quot; command with &quot;collation&quot; and
&quot;readConcern&quot; options,
Start a MongoDB 3.4 replica set with --enableMajorityReadConcern and insert two
documents:
$ mongo
MongoDB Enterprise replset:PRIMARY&gt; db.my_collection.insert({x: 1, y: &quot;One&quot;})
WriteResult({ &quot;nInserted&quot; : 1 })
MongoDB Enterprise replset:PRIMARY&gt; db.my_collection.insert({x: 2, y: &quot;Two&quot;})
WriteResult({ &quot;nInserted&quot; : 1 })
Build and run the example:
gcc example-command-with-opts.c -o example-command-with-opts $(pkg-config
--cflags --libs libmongoc-1.0)
./example-command-with-opts [CONNECTION_STRING]
cloneCollectionAsCapped: { &quot;ok&quot; : 1 }
distinct: { &quot;values&quot; : [ 1, 2 ], &quot;ok&quot; : 1 }
*/
#include &lt;mongoc/mongoc.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
   mongoc_client_t *client;
   const char *uri_string = &quot;mongodb://127.0.0.1/?appname=client-example&quot;;
   mongoc_uri_t *uri;
   bson_t *cmd;
   bson_t *opts;
   mongoc_write_concern_t *write_concern;
   mongoc_read_prefs_t *read_prefs;
   mongoc_read_concern_t *read_concern;
   bson_t reply;
   bson_error_t error;
   char *json;
   mongoc_init();
   if (argc &gt; 1) {
      uri_string = argv[1];
   }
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
   cmd = BCON_NEW(&quot;cloneCollectionAsCapped&quot;,
                  BCON_UTF8(&quot;my_collection&quot;),
                  &quot;toCollection&quot;,
                  BCON_UTF8(&quot;my_capped_collection&quot;),
                  &quot;size&quot;,
                  BCON_INT64(1024 * 1024));
   /* include write concern &quot;majority&quot; in command options */
   write_concern = mongoc_write_concern_new();
   mongoc_write_concern_set_wmajority(write_concern, 10000 /* wtimeoutMS */);
   opts = bson_new();
   mongoc_write_concern_append(write_concern, opts);
   if (mongoc_client_write_command_with_opts(client, &quot;test&quot;, cmd, opts, &amp;reply, &amp;error)) {
      json = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;cloneCollectionAsCapped: %s\n&quot;, json);
      bson_free(json);
   } else {
      fprintf(stderr, &quot;cloneCollectionAsCapped: %s\n&quot;, error.message);
   }
   bson_free(cmd);
   bson_free(opts);
   /* distinct values of &quot;x&quot; in &quot;my_collection&quot; where &quot;y&quot; sorts after &quot;one&quot; */
   cmd = BCON_NEW(&quot;distinct&quot;,
                  BCON_UTF8(&quot;my_collection&quot;),
                  &quot;key&quot;,
                  BCON_UTF8(&quot;x&quot;),
                  &quot;query&quot;,
                  &quot;{&quot;,
                  &quot;y&quot;,
                  &quot;{&quot;,
                  &quot;$gt&quot;,
                  BCON_UTF8(&quot;one&quot;),
                  &quot;}&quot;,
                  &quot;}&quot;);
   read_prefs = mongoc_read_prefs_new(MONGOC_READ_SECONDARY);
   /* &quot;One&quot; normally sorts before &quot;one&quot;; make &quot;One&quot; sort after &quot;one&quot; */
   opts = BCON_NEW(&quot;collation&quot;, &quot;{&quot;, &quot;locale&quot;, BCON_UTF8(&quot;en_US&quot;), &quot;caseFirst&quot;, BCON_UTF8(&quot;lower&quot;), &quot;}&quot;);
   /* add a read concern to &quot;opts&quot; */
   read_concern = mongoc_read_concern_new();
   mongoc_read_concern_set_level(read_concern, MONGOC_READ_CONCERN_LEVEL_MAJORITY);
   mongoc_read_concern_append(read_concern, opts);
   if (mongoc_client_read_command_with_opts(client, &quot;test&quot;, cmd, read_prefs, opts, &amp;reply, &amp;error)) {
      json = bson_as_canonical_extended_json(&amp;reply, NULL);
      printf(&quot;distinct: %s\n&quot;, json);
      bson_free(json);
   } else {
      fprintf(stderr, &quot;distinct: %s\n&quot;, error.message);
   }
   bson_destroy(cmd);
   bson_destroy(opts);
   bson_destroy(&amp;reply);
   mongoc_read_prefs_destroy(read_prefs);
   mongoc_read_concern_destroy(read_concern);
   mongoc_write_concern_destroy(write_concern);
   mongoc_uri_destroy(uri);
   mongoc_client_destroy(client);
   mongoc_cleanup();
   return EXIT_SUCCESS;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

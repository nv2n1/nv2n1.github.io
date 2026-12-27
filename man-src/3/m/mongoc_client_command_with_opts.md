---
title: "mongoc_client_command_with_opts(3)"
name: "mongoc_client_command_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_command_with_opts/"
description: "mongoc_client_command_with_opts – Execute a command on the server, interpreting opts according to the MongoDB server version."
---

<pre><code>bool
mongoc_client_command_with_opts (
   mongoc_client_t *client,
   const char *db_name,
   const bson_t *command,
   const mongoc_read_prefs_t *read_prefs,
   const bson_t *opts,
   bson_t *reply,
   bson_error_t *error);</code></pre><p>Execute a command on the server, interpreting opts according to the MongoDB server version. To send a raw command to the server without any of this logic, use mongoc_client_command_simple().</p><p>Read preferences, read and write concern, and collation can be overridden by various sources. The highest-priority sources for these options are listed first:</p><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Read Preferences</td> <td style="border-right-style: solid;">Read Concern</td> <td style="border-right-style: solid;">Write Concern</td> <td>Collation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>read_prefs</b></td> <td style="border-right-style: solid;"><b>opts</b></td> <td style="border-right-style: solid;"><b>opts</b></td> <td><b>opts</b></td> </tr> <tr> <td style="border-right-style: solid;">Transaction</td> <td style="border-right-style: solid;">Transaction</td> <td style="border-right-style: solid;">Transaction</td> <td></td> </tr>
</table><p>In a transaction, read concern and write concern are prohibited in opts and the read preference must be primary or NULL. See the example for transactions and for the "distinct" command with opts.</p><p>reply is always initialized, and must be freed with bson_destroy() &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p><p>This function is not considered a retryable read operation.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>db_name</b>: The name of the database to run the command on.</li> <li><b>command</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the command specification.</li> <li><b>read_prefs</b>: An optional mongoc_read_prefs_t.</li> <li><b>opts</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing additional options.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p><b>opts</b> may be NULL or a BSON document with additional command options:</p> <ul> <li><b>readConcern</b>: Construct a mongoc_read_concern_t and use mongoc_read_concern_append() to add the read concern to <b>opts</b>. See the example code for mongoc_client_read_command_with_opts(). Read concern requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>writeConcern</b>: Construct a mongoc_write_concern_t and use mongoc_write_concern_append() to add the write concern to <b>opts</b>. See the example code for mongoc_client_write_command_with_opts().</li> <li><b>sessionId</b>: First, construct a mongoc_client_session_t with mongoc_client_start_session(). You can begin a transaction with mongoc_client_session_start_transaction(), optionally with a mongoc_transaction_opt_t that overrides the options inherited from <b>client</b>, and use mongoc_client_session_append() to add the session to <b>opts</b>. See the example code for mongoc_client_session_t.</li> <li><b>collation</b>: Configure textual comparisons. See Setting Collation Order &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/bulk/#setting-collation-order&gt;, and the MongoDB Manual entry on Collation &lt;https://www.mongodb.com/docs/manual/reference/collation/&gt;. Collation requires MongoDB 3.2 or later, otherwise an error is returned.</li> <li><b>serverId</b>: To target a specific server, include an int32 &quot;serverId&quot; field. Obtain the id by calling mongoc_client_select_server(), then mongoc_server_description_id() on its return value.</li>
</ul><p>Consult the MongoDB Manual entry on Database Commands &lt;https://www.mongodb.com/docs/manual/reference/command/&gt; for each command's arguments.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>The reply is not parsed for a write concern timeout or write concern error.</p> <h2>EXAMPLE</h2>
<p>See the example code for mongoc_client_read_command_with_opts().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

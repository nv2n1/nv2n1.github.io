---
title: "mongoc_client_command_simple_with_server_id(3)"
name: "mongoc_client_command_simple_with_server_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_command_simple_with_server_id/"
description: "mongoc_client_command_simple_with_server_id – This function executes a command on a specific server, using the database and command specification provided."
---

<pre><code>bool
mongoc_client_command_simple_with_server_id (
   mongoc_client_t *client,
   const char *db_name,
   const bson_t *command,
   const mongoc_read_prefs_t *read_prefs,
   uint32_t server_id,
   bson_t *reply,
   bson_error_t *error);</code></pre><p>This function executes a command on a specific server, using the database and command specification provided.</p><p>This function is not considered a retryable read operation.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>db_name</b>: The name of the database to run the command on.</li> <li><b>read_prefs</b>: An optional mongoc_read_prefs_t.</li> <li><b>server_id</b>: An opaque id specifying which server to use.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or a <b>NULL</b>.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>This function does not check the server response for a write concern error or write concern timeout.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

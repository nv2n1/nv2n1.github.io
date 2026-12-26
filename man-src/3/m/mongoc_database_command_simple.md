---
title: "mongoc_database_command_simple(3)"
name: "mongoc_database_command_simple"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_command_simple/"
description: "mongoc_database_command_simple – Returns true if successful."
---

<pre><code>bool
mongoc_database_command_simple (mongoc_database_t *database,
                                const bson_t *command,
                                const mongoc_read_prefs_t *read_prefs,
                                bson_t *reply,
                                bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>command</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the command.</li> <li><b>read_prefs</b>: An optional mongoc_read_prefs_t. Otherwise, the command uses mode <b>MONGOC_READ_PRIMARY</b>.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><p>The database's read preference, read concern, and write concern are not applied to the command. The parameter <b>reply</b> is initialized even upon failure to simplify memory management.</p>
<p>This function is not considered a retryable read operation.</p> <h2>ERRORS</h2>
<p>Errors are propagated through the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>This function does not check the server response for a write concern error or write concern timeout.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

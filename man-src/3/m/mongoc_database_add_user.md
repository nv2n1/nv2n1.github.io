---
title: "mongoc_database_add_user(3)"
name: "mongoc_database_add_user"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_add_user/"
description: "mongoc_database_add_user – Returns true if the user was successfully added."
---

<pre><code>bool
mongoc_database_add_user (mongoc_database_t *database,
                          const char *username,
                          const char *password,
                          const bson_t *roles,
                          const bson_t *custom_data,
                          bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>username</b>: The name of the user.</li> <li><b>password</b>: The cleartext password for the user.</li> <li><b>roles</b>: An optional <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; for roles.</li> <li><b>custom_data</b>: A optional <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; for extra data.</li> <li><b>error</b>: A location for a bson_error_t or <b>NULL</b>.</li>
</ul><p>This function shall create a new user with access to <b>database</b>.</p>
<p><b>Warning:</b></p> <p>Do not call this function without TLS.</p><h2>ERRORS</h2>
<p>Errors are returned through the <b>error</b> parameter and can include socket or other server side failures.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the user was successfully added. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

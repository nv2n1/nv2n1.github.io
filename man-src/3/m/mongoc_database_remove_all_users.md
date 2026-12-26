---
title: "mongoc_database_remove_all_users(3)"
name: "mongoc_database_remove_all_users"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_remove_all_users/"
description: "mongoc_database_remove_all_users – This function will remove all users configured to access database."
---

<pre><code>bool
mongoc_database_remove_all_users (mongoc_database_t *database,
                                  bson_error_t *error);</code></pre><p>This function will remove all users configured to access database.</p><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter. This may fail if there are socket errors or the current user is not authorized to perform the given command.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

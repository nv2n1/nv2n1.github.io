---
title: "mongoc_client_session_append(3)"
name: "mongoc_client_session_append"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_append/"
description: "mongoc_client_session_append – This function appends a logical session id to command options."
---

<pre><code>bool
mongoc_client_session_append (const mongoc_client_session_t *client_session,
                              bson_t *opts,
                              bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>client_session</b>: A pointer to a mongoc_client_session_t.</li> <li><b>opts</b>: A pointer to a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function appends a logical session id to command options. Use it to configure a session for any function that takes an options document, such as mongoc_client_write_command_with_opts().</p>
<p>It is an error to use a session for unacknowledged writes.</p> <h2>RETURNS</h2>
<p>Returns true on success. If any arguments are invalid, returns false and fills out <b>error</b>.</p> <h2>EXAMPLE</h2>
<p>See the example code for mongoc_client_session_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

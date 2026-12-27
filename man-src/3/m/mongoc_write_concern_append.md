---
title: "mongoc_write_concern_append(3)"
name: "mongoc_write_concern_append"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_append/"
description: "mongoc_write_concern_append – This function appends a write concern to command options."
---

<pre><code>bool
mongoc_write_concern_append (mongoc_write_concern_t *write_concern,
                             bson_t *command);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>write_concern</b>: A pointer to a mongoc_write_concern_t.</li> <li><b>command</b>: A pointer to a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function appends a write concern to command options. It is useful for appending a write concern to command options before passing them to mongoc_client_write_command_with_opts() or a related function that takes an options document.</p> <h2>RETURNS</h2>
<p>Returns true on success. If any arguments are invalid, returns false and logs an error.</p> <h2>EXAMPLE</h2>
<p>See the example code for mongoc_client_write_command_with_opts().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

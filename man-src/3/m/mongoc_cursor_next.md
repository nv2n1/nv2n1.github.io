---
title: "mongoc_cursor_next(3)"
name: "mongoc_cursor_next"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_next/"
description: "mongoc_cursor_next – This function shall iterate the underlying cursor, setting bson to the next document."
---

<pre><code>bool
mongoc_cursor_next (mongoc_cursor_t *cursor, const bson_t **bson);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>bson</b>: A location for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function shall iterate the underlying cursor, setting <b>bson</b> to the next document.</p>
<p>This function is a blocking function.</p> <h2>RETURNS</h2>
<p>This function returns true if a valid bson document was read from the cursor. Otherwise, false if there was an error or the cursor was exhausted.</p>
<p>Errors can be determined with the mongoc_cursor_error() function.</p> <h2>LIFECYCLE</h2>
<p>The bson objects set in this function are ephemeral and good until the next call. This means that you must copy the returned bson if you wish to retain it beyond the lifetime of a single call to mongoc_cursor_next().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

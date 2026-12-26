---
title: "mongoc_cursor_error(3)"
name: "mongoc_cursor_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_error/"
description: "mongoc_cursor_error – This function checks to see if an error has occurred while iterating the cursor."
---

<pre><code>bool
mongoc_cursor_error (mongoc_cursor_t *cursor, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function checks to see if an error has occurred while iterating the cursor.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>false if no error has occurred, otherwise true and error is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---
title: "mongoc_cursor_set_limit(3)"
name: "mongoc_cursor_set_limit"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_set_limit/"
description: "mongoc_cursor_set_limit – Limits the number of documents in the result set."
---

<pre><code>bool
mongoc_cursor_set_limit (mongoc_cursor_t *cursor, int64_t limit);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>limit</b>: The maximum number of documents to retrieve for this query.</li>
</ul><h2>DESCRIPTION</h2>
<p>Limits the number of documents in the result set.</p>
<p>This function is useful for setting the limit on a cursor after the cursor is created, but before any calls to mongoc_cursor_next(). It can also be used to pass a negative limit: The <b>limit</b> parameter to <b>mongoc_cursor_set_limit</b> is signed.</p>
<p>Calling this function after mongoc_cursor_next() has no effect.</p>
<p>This is not applicable to all cursors. Calling mongoc_cursor_set_limit() on a cursor returned by mongoc_client_find_databases_with_opts(), mongoc_database_find_collections_with_opts(), or mongoc_collection_find_indexes_with_opts() will not change the results.</p> <h2>RETURNS</h2>
<p>Returns true on success. If any arguments are invalid, returns false and leaves the limit unchanged.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

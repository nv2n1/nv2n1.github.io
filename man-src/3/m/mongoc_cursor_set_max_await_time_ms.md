---
title: "mongoc_cursor_set_max_await_time_ms(3)"
name: "mongoc_cursor_set_max_await_time_ms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_set_max_await_time_ms/"
description: "mongoc_cursor_set_max_await_time_ms – The maximum amount of time for the server to wait on new documents to satisfy a tailable cursor query."
---

<pre><code>void
mongoc_cursor_set_max_await_time_ms (mongoc_cursor_t *cursor,
                                     uint32_t max_await_time_ms);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>max_await_time_ms</b>: A timeout in milliseconds.</li>
</ul><h2>DESCRIPTION</h2>
<p>The maximum amount of time for the server to wait on new documents to satisfy a tailable cursor query. Only applies if the cursor is created from mongoc_collection_find_with_opts() with &quot;tailable&quot; and &quot;awaitData&quot; options, and the server is MongoDB 3.2 or later. See the documentation for maxTimeMS and the &quot;getMore&quot; command &lt;https://www.mongodb.com/docs/master/reference/command/getMore/&gt;.</p>
<p>The <b>max_await_time_ms</b> cannot be changed after the first call to mongoc_cursor_next().</p>
<p>This is not applicable to all cursors. Calling mongoc_cursor_set_batch_size() on a cursor returned by mongoc_client_find_databases_with_opts(), mongoc_database_find_collections_with_opts(), or mongoc_collection_find_indexes_with_opts() will not change the results.</p>
<p>Note: although <b>max_await_time_ms</b> is a uint32_t, it is possible to set it as a uint64_t through the options arguments in some cursor returning functions like mongoc_collection_find_with_opts().</p>
<p><b>See also:</b></p> <pre>Tailable Cursors. &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/libmongoc/guides/cursors/#tailable-cursors&gt;</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

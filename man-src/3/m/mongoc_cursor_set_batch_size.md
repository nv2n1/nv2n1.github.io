---
title: "mongoc_cursor_set_batch_size(3)"
name: "mongoc_cursor_set_batch_size"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_set_batch_size/"
description: "mongoc_cursor_set_batch_size – Limits the number of documents returned in one batch."
---

<pre><code>void
mongoc_cursor_set_batch_size (mongoc_cursor_t *cursor, uint32_t batch_size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>cursor</b>: A mongoc_cursor_t.</li> <li><b>batch_size</b>: The requested number of documents per batch.</li>
</ul><h2>DESCRIPTION</h2>
<p>Limits the number of documents returned in one batch. Each batch requires a round trip to the server. If the batch size is zero, the cursor uses the server-defined maximum batch size.</p>
<p>See Cursor Batches &lt;https://www.mongodb.com/docs/manual/core/cursors/#cursor-batches&gt; in the MongoDB Manual.</p>
<p>This is not applicable to all cursors. Calling mongoc_cursor_set_batch_size() on a cursor returned by mongoc_client_find_databases_with_opts(), mongoc_database_find_collections_with_opts(), or mongoc_collection_find_indexes_with_opts() will not change the results.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

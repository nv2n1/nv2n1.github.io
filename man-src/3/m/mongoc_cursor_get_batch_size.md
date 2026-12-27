---
title: "mongoc_cursor_get_batch_size(3)"
name: "mongoc_cursor_get_batch_size"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_cursor_get_batch_size/"
description: "mongoc_cursor_get_batch_size – Retrieve the cursor's batch size, the maximum number of documents returned per round trip to the server."
---

<pre><code>uint32_t
mongoc_cursor_get_batch_size (const mongoc_cursor_t *cursor);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>cursor</b>: A mongoc_cursor_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Retrieve the cursor's batch size, the maximum number of documents returned per round trip to the server. A batch size of zero means the cursor accepts the server's maximum batch size.</p>
<p>See Cursor Batches &lt;https://www.mongodb.com/docs/manual/core/cursors/#cursor-batches&gt; in the MongoDB Manual.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

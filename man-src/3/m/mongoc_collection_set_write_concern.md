---
title: "mongoc_collection_set_write_concern(3)"
name: "mongoc_collection_set_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_set_write_concern/"
description: "mongoc_collection_set_write_concern – Sets the write concern to use for operations on collection."
---

<pre><code>void
mongoc_collection_set_write_concern (
   mongoc_collection_t *collection,
   const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>write_concern</b>: A mongoc_write_concern_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the write concern to use for operations on <b>collection</b>.</p>
<p>The default write concern is MONGOC_WRITE_CONCERN_W_DEFAULT: the driver blocks awaiting basic acknowledgement of write operations from MongoDB. This is the correct write concern for the great majority of applications.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

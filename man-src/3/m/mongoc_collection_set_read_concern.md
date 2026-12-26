---
title: "mongoc_collection_set_read_concern(3)"
name: "mongoc_collection_set_read_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_set_read_concern/"
description: "mongoc_collection_set_read_concern – Sets the read concern to use for operations on collection."
---

<pre><code>void
mongoc_collection_set_read_concern (mongoc_collection_t *collection,
                                    const mongoc_read_concern_t *read_concern);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>read_concern</b>: A mongoc_read_concern_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the read concern to use for operations on <b>collection</b>.</p>
<p>The default read concern is empty: No readConcern is sent to the server unless explicitly configured.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

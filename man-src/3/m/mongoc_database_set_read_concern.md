---
title: "mongoc_database_set_read_concern(3)"
name: "mongoc_database_set_read_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_set_read_concern/"
description: "mongoc_database_set_read_concern – This function sets the read concern to use on operations performed with database."
---

<pre><code>void
mongoc_database_set_read_concern (mongoc_database_t *database,
                                  const mongoc_read_concern_t *read_concern);</code></pre><p>This function sets the read concern to use on operations performed with database. Collections created with mongoc_database_get_collection() after this call will inherit this read concern.</p><p>The default read concern is empty: No readConcern is sent to the server unless explicitly configured.</p><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>read_concern</b>: A mongoc_read_concern_t.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

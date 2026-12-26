---
title: "mongoc_database_set_write_concern(3)"
name: "mongoc_database_set_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_set_write_concern/"
description: "mongoc_database_set_write_concern – This function sets the write concern to use on operations performed with database."
---

<pre><code>void
mongoc_database_set_write_concern (mongoc_database_t *database,
                                   const mongoc_write_concern_t *write_concern);</code></pre><p>This function sets the write concern to use on operations performed with database. Collections created with mongoc_database_get_collection() after this call will inherit this write concern.</p><p>The default write concern is MONGOC_WRITE_CONCERN_W_DEFAULT: the driver blocks awaiting basic acknowledgement of write operations from MongoDB. This is the correct write concern for the great majority of applications.</p><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>write_concern</b>: A mongoc_write_concern_t.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

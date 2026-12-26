---
title: "mongoc_write_concern_set_w(3)"
name: "mongoc_write_concern_set_w"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_set_w/"
description: "mongoc_write_concern_set_w – Sets the w value for the write concern."
---

<pre><code>void
mongoc_write_concern_set_w (mongoc_write_concern_t *write_concern, int32_t w);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>write_concern</b>: A mongoc_write_concern_t.</li> <li><b>w</b>: Use <b>MONGOC_WRITE_CONCERN_W_DEFAULT</b>, <b>MONGOC_WRITE_CONCERN_W_UNACKNOWLEDGED</b>, <b>MONGOC_WRITE_CONCERN_W_MAJORITY</b>, or a positive integer.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the <b>w</b> value for the write concern. See mongoc_write_concern_t for more information on this setting.</p>
<p>Unacknowledged writes are not causally consistent. If you execute a write operation with a mongoc_write_concern_t on which you have called mongoc_write_concern_set_w() with a value of <b>MONGOC_WRITE_CONCERN_W_UNACKNOWLEDGED</b>, the write does not participate in causal consistency, even when executed with a mongoc_client_session_t.</p>
<p>Beginning in version 1.9.0, this function can now alter the write concern after it has been used in an operation. Previously, using the struct with an operation would mark it as &quot;frozen&quot; and calling this function would log a warning instead instead of altering the write concern.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

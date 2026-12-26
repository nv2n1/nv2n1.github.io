---
title: "mongoc_write_concern_set_wtag(3)"
name: "mongoc_write_concern_set_wtag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_set_wtag/"
description: "mongoc_write_concern_set_wtag – Sets the write tag that must be satisfied for the write to indicate success."
---

<pre><code>void
mongoc_write_concern_set_wtag (mongoc_write_concern_t *write_concern,
                               const char *tag);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>write_concern</b>: A mongoc_write_concern_t.</li> <li><b>tag</b>: A string containing the write tag.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the write tag that must be satisfied for the write to indicate success. Write tags are preset write concerns configured on your MongoDB server. See mongoc_write_concern_t for more information on this setting.</p>
<p>Beginning in version 1.9.0, this function can now alter the write concern after it has been used in an operation. Previously, using the struct with an operation would mark it as &quot;frozen&quot; and calling this function would log a warning instead instead of altering the write concern.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

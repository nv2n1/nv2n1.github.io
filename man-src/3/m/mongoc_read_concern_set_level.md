---
title: "mongoc_read_concern_set_level(3)"
name: "mongoc_read_concern_set_level"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_concern_set_level/"
description: "mongoc_read_concern_set_level – Sets the read concern level."
---

<pre><code>bool
mongoc_read_concern_set_level (mongoc_read_concern_t *read_concern,
                               const char *level);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>read_concern</b>: A mongoc_read_concern_t.</li> <li><b>level</b>: The readConcern level to use.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the read concern level. See mongoc_read_concern_t for details.</p>
<p>Beginning in version 1.9.0, this function can now alter the read concern after it has been used in an operation. Previously, using the struct with an operation would mark it as &quot;frozen&quot; and calling this function would return <b>false</b> instead of altering the read concern.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the read concern level was set, or <b>false</b> otherwise.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

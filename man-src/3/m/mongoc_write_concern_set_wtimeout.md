---
title: "mongoc_write_concern_set_wtimeout(3)"
name: "mongoc_write_concern_set_wtimeout"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_set_wtimeout/"
description: "mongoc_write_concern_set_wtimeout – Set the timeout in milliseconds that the server should wait before returning with a write concern timeout."
---

<pre><code>void
mongoc_write_concern_set_wtimeout (mongoc_write_concern_t *write_concern,
                                   int32_t wtimeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>write_concern</b>: A mongoc_write_concern_t.</li> <li><b>wtimeout_msec</b>: A positive <b>int32_t</b> or zero.</li>
</ul><h2>DESCRIPTION</h2>
<p>Set the timeout in milliseconds that the server should wait before returning with a write concern timeout. This is not the same as a socket timeout. A value of zero may be used to indicate no write concern timeout.</p>
<p>Beginning in version 1.9.0, this function can now alter the write concern after it has been used in an operation. Previously, using the struct with an operation would mark it as &quot;frozen&quot; and calling this function would log a warning instead instead of altering the write concern.</p>
<p><b>See also:</b></p> <pre>mongoc_write_concern_get_wtimeout() and mongoc_write_concern_set_wtimeout_int64().</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

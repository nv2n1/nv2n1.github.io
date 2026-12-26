---
title: "mongoc_write_concern_set_wmajority(3)"
name: "mongoc_write_concern_set_wmajority"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_set_wmajority/"
description: "mongoc_write_concern_set_wmajority – Sets if the write must have been propagated to a majority of nodes before indicating write success."
---

<pre><code>void
mongoc_write_concern_set_wmajority (mongoc_write_concern_t *write_concern,
                                    int32_t wtimeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>write_concern</b>: A mongoc_write_concern_t.</li> <li><b>wtimeout_msec</b>: A positive <b>int32_t</b> or zero. If you need to set wtimeout with an <b>int64_t</b>, use mongoc_write_concern_set_wtimeout_int64().</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets if the write must have been propagated to a majority of nodes before indicating write success.</p>
<p>The timeout specifies how long, in milliseconds, the server should wait before indicating that the write has failed. This is not the same as a socket timeout. A value of zero may be used to indicate no timeout.</p>
<p>Beginning in version 1.9.0, this function can now alter the write concern after it has been used in an operation. Previously, using the struct with an operation would mark it as &quot;frozen&quot; and calling this function would log a warning instead instead of altering the write concern.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

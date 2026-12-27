---
title: "mongoc_uri_set_write_concern(3)"
name: "mongoc_uri_set_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_write_concern/"
description: "mongoc_uri_set_write_concern – Sets a MongoDB URI's write concern option, after the URI has been parsed from a string."
---

<pre><code>void
mongoc_uri_set_write_concern (mongoc_uri_t *uri,
                              const mongoc_write_concern_t *wc);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>rc</b>: A mongoc_write_concern_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets a MongoDB URI's write concern option, after the URI has been parsed from a string.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

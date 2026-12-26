---
title: "mongoc_uri_get_options(3)"
name: "mongoc_uri_get_options"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_options/"
description: "mongoc_uri_get_options – Fetches a bson document containing all of the options provided after the ?"
---

<pre><code>const bson_t *
mongoc_uri_get_options (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches a bson document containing all of the options provided after the <b>?</b> of a URI.</p> <h2>RETURNS</h2>
<p>A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; which should not be modified or freed if <b>uri</b> has options provided, otherwise <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

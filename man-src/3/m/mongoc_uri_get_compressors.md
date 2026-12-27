---
title: "mongoc_uri_get_compressors(3)"
name: "mongoc_uri_get_compressors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_compressors/"
description: "mongoc_uri_get_compressors – Returns a bson document with the enabled compressors as the keys or an empty document if no compressors were provided."
---

<pre><code>const bson_t *
mongoc_uri_get_compressors (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns a bson document with the enabled compressors as the keys or an empty document if no compressors were provided.</p> <h2>EXAMPLE</h2> 
<pre>mongoc_client_t *client;
mongoc_uri_t *uri;
uri = mongoc_uri_new (&quot;mongodb://localhost/?compressors=zlib,snappy,zstd&quot;);
if (bson_has_field (mongoc_uri_get_compressors (uri), &quot;snappy&quot;)) {
   /* snappy enabled */
}
</pre>
<h2>RETURNS</h2>
<p>A bson_t * which should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

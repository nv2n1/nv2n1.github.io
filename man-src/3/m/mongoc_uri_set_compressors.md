---
title: "mongoc_uri_set_compressors(3)"
name: "mongoc_uri_set_compressors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_compressors/"
description: "mongoc_uri_set_compressors – Sets the URI's compressors, after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_compressors (mongoc_uri_t *uri, const char *compressors);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>compressors</b>: A string consisting of one or more comma (,) separated compressors names (e.g. &quot;snappy,zlib&quot;) or <b>NULL</b>. Passing <b>NULL</b> or an empty string clears any existing compressors set on <b>uri</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the URI's compressors, after the URI has been parsed from a string. Will overwrite any previously set value.</p> <h2>EXAMPLE</h2> 
<pre>mongoc_client_t *client;
mongoc_uri_t *uri;
uri = mongoc_uri_new (&quot;mongodb://localhost/&quot;);
mongoc_uri_set_compressors (uri, &quot;snappy,zlib,zstd&quot;);
mongoc_client_new_from_uri (uri);
/* Snappy &amp; zlib &amp; zstd compressors are enabled */
</pre>
<h2>RETURNS</h2>
<p>Returns false if the option cannot be set, for example if <b>compressors</b> is not valid UTF-8. Logs a warning to stderr with the MONGOC_WARNING macro if compressor is not available.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

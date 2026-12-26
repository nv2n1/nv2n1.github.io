---
title: "mongoc_uri_unescape(3)"
name: "mongoc_uri_unescape"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_unescape/"
description: "mongoc_uri_unescape – Unescapes an URI encoded string."
---

<pre><code>char *
mongoc_uri_unescape (const char *escaped_string);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>escaped_string</b>: A utf8 encoded string.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Unescapes an URI encoded string. For example, &quot;%40&quot; would become &quot;@&quot;.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated string that should be freed with <b>bson_free()</b> &lt;https://www.mongoc.org/libbson/current/bson_free.html&gt;. If <b>escaped_string</b> contains an invalid UTF-8 character or an invalid escape sequence, returns <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

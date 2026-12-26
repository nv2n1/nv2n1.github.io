---
title: "mongoc_uri_new(3)"
name: "mongoc_uri_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_new/"
description: "mongoc_uri_new – Calls mongoc_uri_new_with_error()."
---

<pre><code>mongoc_uri_t *
mongoc_uri_new (const char *uri_string);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri_string</b>: A string containing a URI.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Calls mongoc_uri_new_with_error().</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_uri_t if successful. Otherwise <b>NULL</b>, using MONGOC_WARNING on error.</p>
<p><b>Warning:</b></p> <p>Failure to handle the result of this function is a programming error.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

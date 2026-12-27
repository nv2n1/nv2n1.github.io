---
title: "mongoc_server_api_version_to_string(3)"
name: "mongoc_server_api_version_to_string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_version_to_string/"
description: "mongoc_server_api_version_to_string – Returns the string representation of version, or NULL if version has no string representation."
---

<pre><code>const char *
mongoc_server_api_version_to_string (mongoc_server_api_version_t version);</code></pre><p>Returns the string representation of version, or NULL if version has no string representation.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>version</b>: A mongoc_server_api_version_t</dd>
</dl><h2>RETURNS</h2>
<p>Returns the string representation of <b>version</b> or NULL. The returned string should not be freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

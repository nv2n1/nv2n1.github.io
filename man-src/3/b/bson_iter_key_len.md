---
title: "bson_iter_key_len(3)"
name: "bson_iter_key_len"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_key_len/"
description: "bson_iter_key_len – Fetches the length of the key for the current element observed by iter."
---

<pre><code>uint32_t
bson_iter_key_len (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the length of the key for the current element observed by <b>iter</b>. This is a constant time computation, and therefore faster than calling <b>strlen()</b> on a key returned by bson_iter_key().</p> <h2>RETURNS</h2>
<p>An integer representing the key length.</p>
<p><b>See also:</b></p> <pre>bson_iter_key() to retrieve current key.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

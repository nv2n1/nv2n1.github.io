---

title: "bson_iter_key(3)"
name: "bson_iter_key"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_key/"
description: "bson_iter_key – Fetches the key for the current element observed by iter."
---

<pre><code>const char *
bson_iter_key (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the key for the current element observed by <b>iter</b>.</p> <h2>RETURNS</h2>
<p>A string which should not be modified or freed.</p>
<p><b>See also:</b></p> <pre>bson_iter_key_len() to retrieve the length of the key in constant time.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

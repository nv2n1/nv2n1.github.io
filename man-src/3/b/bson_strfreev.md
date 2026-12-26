---

title: "bson_strfreev(3)"
name: "bson_strfreev"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strfreev/"
description: "bson_strfreev – This will free each string in a NULL-terminated array of strings and then the array itself."
---

<pre><code>void
bson_strfreev (char **strv);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>strv</b>: A NULL-terminated array of strings to free, including the array.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This will free each string in a NULL-terminated array of strings and then the array itself.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

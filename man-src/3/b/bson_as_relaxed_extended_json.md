---
title: "bson_as_relaxed_extended_json(3)"
name: "bson_as_relaxed_extended_json"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_as_relaxed_extended_json/"
description: "bson_as_relaxed_extended_json() encodes bson as a UTF-8 string in Relaxed Extended JSON."
---

<pre><code>char *
bson_as_relaxed_extended_json (const bson_t *bson, size_t *length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>length</b>: An optional location for the length of the resulting string.</li>
</ul><h2>DESCRIPTION</h2>
<p>bson_as_relaxed_extended_json() encodes <b>bson</b> as a UTF-8 string in Relaxed Extended JSON. See MongoDB Extended JSON format &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md&gt; for a description of Extended JSON formats.</p>
<p>The caller is responsible for freeing the resulting UTF-8 encoded string by calling bson_free() with the result.</p>
<p>If non-NULL, <b>length</b> will be set to the length of the result in bytes.</p> <h2>RETURNS</h2>
<p>If successful, a newly allocated UTF-8 encoded string and <b>length</b> is set.</p>
<p>Upon failure, NULL is returned.</p> <h2>EXAMPLE</h2> 
<pre>bson_t *b = BCON_NEW(&quot;foo&quot;, BCON_INT32(123));
char *str = bson_as_relaxed_extended_json(b, NULL);
printf(&quot;Relaxed Extended JSON: %s\n&quot;, str);
// Prints:
// Relaxed Extended JSON: { &quot;foo&quot; : 123 }
bson_free(str);
bson_destroy(b);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---

title: "bson_iter_dup_utf8(3)"
name: "bson_iter_dup_utf8"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_dup_utf8/"
description: "bson_iter_dup_utf8 – This function is similar to bson_iter_utf8() except that it calls bson_strndup() on the result."
---

<pre><code>char *
bson_iter_dup_utf8 (const bson_iter_t *iter, uint32_t *length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>length</b>: An optional location for the length of the UTF-8 encoded string.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function is similar to bson_iter_utf8() except that it calls bson_strndup() on the result.</p> <h2>RETURNS</h2>
<p>A newly allocated string that should be freed with bson_free().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

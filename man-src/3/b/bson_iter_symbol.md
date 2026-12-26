---

title: "bson_iter_symbol(3)"
name: "bson_iter_symbol"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_symbol/"
description: "bson_iter_symbol – The symbol element type is DEPRECATED in the bson specification at <http://bsonspec.org>."
---

<pre><code>const char *
bson_iter_symbol (const bson_iter_t *iter, uint32_t *length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>length</b>: A uint32_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The symbol element type is <i>DEPRECATED</i> in the bson specification at &lt;http://bsonspec.org&gt;.</p>
<p>The bson_iter_symbol() function shall return the contents of a BSON_TYPE_SYMBOL element.</p>
<p>If non-NULL, <b>length</b> will be set to the length of the resulting string.</p> <h2>RETURNS</h2>
<p>The symbol and <b>length</b> is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

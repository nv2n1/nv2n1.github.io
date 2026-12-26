---

title: "bson_compare(3)"
name: "bson_compare"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_compare/"
description: "bson_compare – The bson_compare() function shall compare two bson documents for equality."
---

<pre><code>int
bson_compare (const bson_t *bson, const bson_t *other);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>other</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_compare() function shall compare two bson documents for equality.</p>
<p>This can be useful in conjunction with _qsort()_.</p>
<p>If equal, 0 is returned.</p>
<p><b>Tip:</b></p> <p>This function uses _memcmp()_ internally, so the semantics are the same.</p><h2>RETURNS</h2>
<p>less than zero, zero, or greater than zero in <b>qsort()</b> style.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

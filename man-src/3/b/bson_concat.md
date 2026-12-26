---

title: "bson_concat(3)"
name: "bson_concat"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_concat/"
description: "bson_concat – The bson_concat() function shall append the contents of src to dst."
---

<pre><code>bool
bson_concat (bson_t *dst, const bson_t *src);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>dst</b>: A bson_t.</li> <li><b>src</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_concat() function shall append the contents of <b>src</b> to <b>dst</b>.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful; <b>false</b> if the operation would overflow the maximum document size or another invalid state is detected.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---

title: "bson_iter_bool(3)"
name: "bson_iter_bool"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_bool/"
description: "bson_iter_bool – The bson_iter_bool() function shall return the boolean value of a BSON_TYPE_BOOL element."
---

<pre><code>#define BSON_ITER_HOLDS_BOOL(iter) (bson_iter_type ((iter)) == BSON_TYPE_BOOL)
bool
bson_iter_bool (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_bool()</b> function shall return the boolean value of a BSON_TYPE_BOOL element. It is a programming error to call this function on an element other than BSON_TYPE_BOOL. You can check this with bson_iter_type() or <b>BSON_ITER_HOLDS_BOOL()</b>.</p> <h2>RETURNS</h2>
<p>Either <b>true</b> or <b>false</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

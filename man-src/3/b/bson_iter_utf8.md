---

title: "bson_iter_utf8(3)"
name: "bson_iter_utf8"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_utf8/"
description: "bson_iter_utf8 – The bson_iter_utf8() function shall retrieve the contents of a BSON_TYPE_UTF8 element currently observed by iter."
---

<pre><code>#define BSON_ITER_HOLDS_UTF8(iter) (bson_iter_type ((iter)) == BSON_TYPE_UTF8)
const char *
bson_iter_utf8 (const bson_iter_t *iter, uint32_t *length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>length</b>: An optional location for the length of the resulting UTF-8 encoded string.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_iter_utf8() function shall retrieve the contents of a BSON_TYPE_UTF8 element currently observed by <b>iter</b>.</p>
<p>It is invalid to call this function while observing an element other than BSON_TYPE_UTF8.</p> <h2>RETURNS</h2>
<p>A UTF-8 encoded string that has not been modified or freed.</p>
<p>It is suggested that the caller validate the content is valid UTF-8 before using this in other places. That can be done by calling bson_utf8_validate() or validating the underlying bson_t before iterating it.</p>
<p>Note that not all drivers use multi-byte representation for <b>\0</b> in UTF-8 encodings (commonly referred to as modified-UTF8). You probably want to take a look at the length field when marshaling to other runtimes.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

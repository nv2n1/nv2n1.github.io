---
title: "bson_iter_overwrite_binary(3)"
name: "bson_iter_overwrite_binary"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_overwrite_binary/"
description: "bson_iter_overwrite_binary – The bson_iter_overwrite_binary() function obtains mutable access to a BSON_TYPE_BINARY element in place."
---

<pre><code>void
bson_iter_overwrite_binary (bson_iter_t *iter,
                            bson_subtype_t subtype,
                            uint32_t *binary_len,
                            uint8_t **binary);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>subtype</b>: The expected bson_subtype_t.</li> <li><b>binary_len</b>: A location for the length of <b>binary</b>.</li> <li><b>binary</b>: A location for a pointer to the mutable buffer.</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_overwrite_binary()</b> function obtains mutable access to a BSON_TYPE_BINARY element in place.</p>
<p>This may only be done when the underlying bson document allows mutation.</p>
<p>It is a programming error to call this function when <b>iter</b> is not observing an element of type BSON_TYPE_BINARY and the provided <b>subtype</b>.</p>
<p>The buffer that <b>binary</b> points to is only valid until the iterator's bson_t is otherwise modified or freed.</p>
<p><b>See also:</b></p> <pre>bson_iter_binary()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

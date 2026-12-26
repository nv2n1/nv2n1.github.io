---

title: "bson_copy_to(3)"
name: "bson_copy_to"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_copy_to/"
description: "bson_copy_to – The bson_copy_to() function shall initialize dst with a copy of the contents of src."
---

<pre><code>void
bson_copy_to (const bson_t *src, bson_t *dst);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>src</b>: A bson_t.</li> <li><b>dst</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_copy_to() function shall initialize <b>dst</b> with a copy of the contents of <b>src</b>.</p>
<p><b>dst</b> <i>MUST</i> be an uninitialized bson_t to avoid leaking memory.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

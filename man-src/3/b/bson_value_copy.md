---

title: "bson_value_copy(3)"
name: "bson_value_copy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_value_copy/"
description: "bson_value_copy – This function will copy the boxed content in src into dst."
---

<pre><code>void
bson_value_copy (const bson_value_t *src, bson_value_t *dst);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>src</b>: A bson_value_t to copy from.</li> <li><b>dst</b>: A bson_value_t to copy into.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function will copy the boxed content in <b>src</b> into <b>dst</b>. <b>dst</b> must be freed with bson_value_destroy() when no longer in use. <b>dst</b> <i>MUST</i> be an uninitialized bson_value_t to avoid leaking memory.</p>
<p><b>Note:</b></p> <p>If <b>src</b> represents a BSON UTF-8 string, bson_value_copy() attempts to NULL terminate the copied string in <b>dst</b>. If <b>src.value.v_utf8.len</b> is <i>SIZE_MAX</i>, the copied string is (necessarily) not NULL terminated.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

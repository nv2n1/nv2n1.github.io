---
title: "bson_copy_to_excluding_noinit_va(3)"
name: "bson_copy_to_excluding_noinit_va"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_copy_to_excluding_noinit_va/"
description: "bson_copy_to_excluding_noinit_va – The bson_copy_to_excluding_noinit_va() function shall copy all fields from src to dst except those specified by first_exclude and args."
---

<pre><code>void
bson_copy_to_excluding_noinit_va (const bson_t *src,
                                  bson_t *dst,
                                  const char *first_exclude,
                                  va_list args);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>src</b>: A bson_t.</li> <li><b>dst</b>: A bson_t.</li> <li><b>first_exclude</b>: The first field name to exclude.</li> <li><b>args</b>: A va_list.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_copy_to_excluding_noinit_va() function shall copy all fields from <b>src</b> to <b>dst</b> except those specified by <b>first_exclude</b> and <b>args</b>.</p>
<p>Does <b>not</b> call bson_init() on <b>dst</b>.</p>
<p><b>See also:</b></p> <pre>bson_copy_to_excluding_noinit()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---

title: "bson_zero_free(3)"
name: "bson_zero_free"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_zero_free/"
description: "bson_zero_free – This function behaves like bson_free() except that it zeroes the memory first."
---

<pre><code>void
bson_zero_free (void *mem, size_t size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>mem</b>: A memory region.</li> <li><b>size</b>: The size of <b>mem</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function behaves like bson_free() except that it zeroes the memory first. This can be useful if you are storing passwords or other similarly important data. Note that if it truly is important, you probably want a page protected with <b>mlock()</b> as well to prevent it swapping to disk.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

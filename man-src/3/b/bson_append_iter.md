---

title: "bson_append_iter(3)"
name: "bson_append_iter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_iter/"
description: "bson_append_iter – Appends the value at the current position of iter to the document."
---

<pre><code>bool
bson_append_iter (bson_t *bson,
                  const char *key,
                  int key_length,
                  const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: Optional field name. If NULL, uses bson_iter_key(iter).</li> <li><b>key_length</b>: The length of <b>key</b> or -1 to use strlen().</li> <li><b>iter</b>: A bson_iter_t located on the position of the element to append.</li>
</ul><h2>DESCRIPTION</h2>
<p>Appends the value at the current position of <b>iter</b> to the document.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful; <b>false</b> if the operation would overflow the maximum document size or another invalid state is detected.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

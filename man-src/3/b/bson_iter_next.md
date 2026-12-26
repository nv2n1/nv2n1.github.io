---

title: "bson_iter_next(3)"
name: "bson_iter_next"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_next/"
description: "bson_iter_next – Advances iter to the next element in the document."
---

<pre><code>bool
bson_iter_next (bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Advances <b>iter</b> to the next element in the document.</p> <h2>RETURNS</h2>
<p>true if <b>iter</b> was advanced. Returns false if <b>iter</b> has passed the last element in the document or encountered invalid BSON.</p>
<p>It is a programming error to use <b>iter</b> after this function has returned false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

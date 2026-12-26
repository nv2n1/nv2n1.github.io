---

title: "bson_iter_recurse(3)"
name: "bson_iter_recurse"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_recurse/"
description: "bson_iter_recurse – The bson_iter_recurse() function shall initialize child using the embedded document or array currently observed by iter."
---

<pre><code>bool
bson_iter_recurse (const bson_iter_t *iter, bson_iter_t *child);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>child</b>: A bson_iter_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_iter_recurse() function shall initialize <b>child</b> using the embedded document or array currently observed by <b>iter</b>.</p>
<p>If there was a failure to initialize the <b>iter</b>, false is returned and both <b>iter</b> and <b>child</b> should be considered invalid.</p>
<p>This should only be called when observing an element of type BSON_TYPE_ARRAY or BSON_TYPE_DOCUMENT.</p> <h2>RETURNS</h2>
<p>If <b>iter</b> observes an element of type BSON_TYPE_ARRAY or BSON_TYPE_DOCUMENT, then <b>child</b> is initialized and the function returns <b>true</b>. Otherwise, the function returns <b>false</b> and <b>child</b> is invalid.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

---

title: "bson_iter_find(3)"
name: "bson_iter_find"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_find/"
description: "bson_iter_find – The bson_iter_find() function shall advance iter to the first element named key or exhaust all elements of iter."
---

<pre><code>bool
bson_iter_find (bson_iter_t *iter, const char *key);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>key</b>: A string containing the requested key.</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_find()</b> function shall advance <b>iter</b> to the first element named <b>key</b> or exhaust all elements of <b>iter</b>. If <b>iter</b> is exhausted, false is returned and <b>iter</b> should be considered invalid.</p>
<p><b>key</b> is case-sensitive. For a case-folded version, see bson_iter_find_case().</p> <h2>RETURNS</h2>
<p>true is returned if the requested key was found. If not, <b>iter</b> was exhausted and should now be considered invalid.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

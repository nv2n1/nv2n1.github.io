---

title: "bson_iter_find_descendant(3)"
name: "bson_iter_find_descendant"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_find_descendant/"
description: "bson_iter_find_descendant – The bson_iter_find_descendant() function shall follow standard MongoDB dot notation to recurse into subdocuments."
---

<pre><code>bool
bson_iter_find_descendant (bson_iter_t *iter,
                           const char *dotkey,
                           bson_iter_t *descendant);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>dotkey</b>: A dot-notation key like <b>&quot;a.b.c.d&quot;</b>.</li> <li><b>descendant</b>: A bson_iter_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_iter_find_descendant() function shall follow standard MongoDB dot notation to recurse into subdocuments. <b>descendant</b> will be initialized and advanced to the descendant. If false is returned, both <b>iter</b> and <b>descendant</b> should be considered invalid.</p> <h2>RETURNS</h2>
<p>true is returned if the requested key was found. If not, false is returned and <b>iter</b> was exhausted and should now be considered invalid.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

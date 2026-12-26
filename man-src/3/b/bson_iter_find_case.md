---

title: "bson_iter_find_case(3)"
name: "bson_iter_find_case"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_find_case/"
description: "bson_iter_find_case – Advances iter to the first element matching the name of key or exhausting all elements."
---

<pre><code>bool
bson_iter_find_case (bson_iter_t *iter, const char *key);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>key</b>: An ASCII string containing the field to locate.</li>
</ul><h2>DESCRIPTION</h2>
<p>Advances <b>iter</b> to the first element matching the name of <b>key</b> or exhausting all elements.</p>
<p><b>key</b> is not case-sensitive. The keys will be case-folded to determine a match using the current locale.</p> <h2>RETURNS</h2>
<p>true if <b>key</b> was found.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

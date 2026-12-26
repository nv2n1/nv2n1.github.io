---

title: "bson_iter_regex(3)"
name: "bson_iter_regex"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_regex/"
description: "bson_iter_regex – The bson_iter_regex() function shall retrieve the contents of a BSON_TYPE_REGEX element currently observed by iter."
---

<pre><code>const char *
bson_iter_regex (const bson_iter_t *iter, const char **options);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>options</b>: A (null).</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_iter_regex() function shall retrieve the contents of a BSON_TYPE_REGEX element currently observed by <b>iter</b>.</p>
<p>It is invalid to call this function when not observing an element of type BSON_TYPE_REGEX.</p> <h2>RETURNS</h2>
<p>A string containing the regex which should not be modified or freed. <b>options</b> is set to the options provided for the regex.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

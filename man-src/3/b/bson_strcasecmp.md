---
title: "bson_strcasecmp(3)"
name: "bson_strcasecmp"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_strcasecmp/"
description: "bson_strcasecmp – A portable version of strcasecmp()."
---

<pre><code>int
bson_strcasecmp (const char *s1, const char *s2);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>s1</b>: A string.</li> <li><b>s2</b>: A string.</li>
</ul><h2>DESCRIPTION</h2>
<p>A portable version of <b>strcasecmp()</b>.</p> <h2>RETURNS</h2>
<p>Returns a negative integer if s1 sorts lexicographically before s2, a positive integer if it sorts after, or 0 if they are equivalent, after translating both strings to lower case.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

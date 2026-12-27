---
title: "bson_isspace(3)"
name: "bson_isspace"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_isspace/"
description: "bson_isspace – A safer alternative to isspace with additional bounds checking."
---

<pre><code>bool
bson_isspace (int c);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>c</b>: A character.</dd>
</dl><h2>DESCRIPTION</h2>
<p>A safer alternative to <b>isspace</b> with additional bounds checking.</p>
<p>It is equivalent to <b>isspace</b>, excepts always returns false if <b>c</b> is out of the inclusive bounds [-1, 255].</p> <h2>RETURNS</h2>
<p>A boolean indicating if the <b>c</b> is considered white-space (as determined by the <b>isspace</b> function).</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

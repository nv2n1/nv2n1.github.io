---
title: "mongoc_optional_is_set(3)"
name: "mongoc_optional_is_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_optional_is_set/"
description: "mongoc_optional_is_set – Returns whether a value for a mongoc_optional_t was set."
---

<pre><code>bool
mongoc_optional_is_set (const mongoc_optional_t *opt);</code></pre><p>Returns whether a value for a mongoc_optional_t was set.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opt</b>: A mongoc_optional_t.</dd>
</dl><h2>RETURNS</h2>
<p>Returns <b>true</b> if a value was set, or <b>false</b> otherwise.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>

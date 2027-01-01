---
title: "Catmandu::Fix::set_field(3)"
name: "catmandu-fix-set_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-set_field/"
description: "Catmandu::Fix::set_field – add or change the value of a HASH key or ARRAY index"
---

<p>Catmandu::Fix::set_field – add or change the value of a HASH key or ARRAY index</p> <h2>DESCRIPTION</h2>
<p>Contrary to &quot;add_field&quot;, this will not create the intermediate structures if they are missing.</p> <h2>SYNOPSIS</h2>
<pre><code>   # Change the value of 'foo' to 'bar 123'
   set_field(foo, 'bar 123')
   # Change a deeply nested key
   set_field(my.deep.nested.key, hi)
   # If the second argument is omitted the field has a null value
   add_field(foo)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

---
title: "Catmandu::Fix::add_field(3)"
name: "catmandu-fix-add_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-add_field/"
description: "Catmandu::Fix::add_field – add or change the value of a HASH key or ARRAY index"
---

<p>Catmandu::Fix::add_field – add or change the value of a HASH key or ARRAY index</p> <h2>DESCRIPTION</h2>
<p>Contrary to &quot;set_field&quot;, this will create the intermediate structures if they are missing.</p> <h2>SYNOPSIS</h2>
<pre><code>   # Add a new field 'foo' with value 2
   add_field(foo, 2)
   # Change the value of 'foo' to 'bar 123'
   add_field(foo, 'bar 123')
   # Create a deeply nested key
   add_field(my.deep.nested.key, hi)
   # If the second argument is omitted the field has a null value
   add_field(foo)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

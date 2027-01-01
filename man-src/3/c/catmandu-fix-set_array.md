---
title: "Catmandu::Fix::set_array(3)"
name: "catmandu-fix-set_array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-set_array/"
description: "Catmandu::Fix::set_array – add or change the value of a HASH key or ARRAY index to an array"
---

<p>Catmandu::Fix::set_array – add or change the value of a HASH key or ARRAY index to an array</p> <h2>DESCRIPTION</h2>
<p>Contrary to &quot;add_field&quot;, this will not create the intermediate structures if they are missing.</p> <h2>SYNOPSIS</h2>
<pre><code>   # Change the value of 'foo' to an empty array
   set_array(foo)
   # Or an array with initial contents
   set_array(foo, "a", "b", "c")</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

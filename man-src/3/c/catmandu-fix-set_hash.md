---
title: "Catmandu::Fix::set_hash(3)"
name: "catmandu-fix-set_hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-set_hash/"
description: "Catmandu::Fix::set_hash – add or change the value of a HASH key or ARRAY index to a hash"
---

<p>Catmandu::Fix::set_hash – add or change the value of a HASH key or ARRAY index to a hash</p> <h2>DESCRIPTION</h2>
<p>Contrary to &quot;add_field&quot;, this will not create the intermediate structures if they are missing.</p> <h2>SYNOPSIS</h2>
<pre><code>   # Change the value of 'foo' to an empty hash
   set_hash(foo)
   # Or a hash with initial contents
   set_hash(a: b, c: d)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

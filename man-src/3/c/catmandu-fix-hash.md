---
title: "Catmandu::Fix::hash(3)"
name: "catmandu-fix-hash"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-hash/"
description: "Catmandu::Fix::hash – creates a hash out of an array"
---

<p>Catmandu::Fix::hash – creates a hash out of an array</p> <h2>SYNOPSIS</h2>
<pre><code>   # tags =&gt; ['name', 'Peter', 'age', 12]
   hash(tags)
   # tags =&gt; {name =&gt; 'Peter', age =&gt; 12}</code></pre><h2>DESCRIPTION</h2>
<p>This fix functions transforms array fields to hashes. The number of array elements must be even and fields to be used as field values must be simple strings. String fields and hash fields are left unchanged.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::array, Catmandu::Fix</p>

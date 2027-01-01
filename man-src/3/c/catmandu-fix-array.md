---
title: "Catmandu::Fix::array(3)"
name: "catmandu-fix-array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-array/"
description: "Catmandu::Fix::array – creates an array out of a hash"
---

<p>Catmandu::Fix::array – creates an array out of a hash</p> <h2>SYNOPSIS</h2>
<pre><code>   # tags =&gt; {name =&gt; 'Peter', age =&gt; 12}
   array(tags)
   # tags =&gt; ['name', 'Peter', 'age', 12]</code></pre><h2>DESCRIPTION</h2>
<p>This fix functions transforms hash fields to array. String fields and array fields are left unchanged.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::hash, Catmandu::Fix</p>

---
title: "Catmandu::Fix::assoc(3)"
name: "catmandu-fix-assoc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-assoc/"
description: "Catmandu::Fix::assoc – associate two values as a hash key and value"
---

<p>Catmandu::Fix::assoc – associate two values as a hash key and value</p> <h2>SYNOPSIS</h2>
<pre><code>   # {pairs =&gt; [{key =&gt; 'year', val =&gt; 2009}, {key =&gt; 'subject', val =&gt; 'Perl'}]}
   assoc(fields, pairs.*.key, pairs.*.val)
   # {fields =&gt; {subject =&gt; 'Perl', year =&gt; 2009}, pairs =&gt; [...]}</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

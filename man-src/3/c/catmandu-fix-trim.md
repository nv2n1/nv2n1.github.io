---
title: "Catmandu::Fix::trim(3)"
name: "catmandu-fix-trim"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-trim/"
description: "Catmandu::Fix::trim – trim leading and ending junk from the value of a field"
---

<p>Catmandu::Fix::trim – trim leading and ending junk from the value of a field</p> <h2>SYNOPSIS</h2>
<pre><code>   # the default mode trims whitespace
   # e.g. foo =&gt; '   abc   ';
   trim(foo) # foo =&gt; 'abc';
   trim(foo, whitespace) # foo =&gt; 'abc';
   
   # trim non-word characters
   # e.g. foo =&gt; '   abc  / : .';
   trim(foo, nonword) # foo =&gt; 'abc';
   # trim accents
   # e.g. foo =&gt; 'français' ;
   trim(foo,diacritics) # foo =&gt; 'francais'</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

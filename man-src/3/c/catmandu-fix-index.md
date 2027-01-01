---
title: "Catmandu::Fix::index(3)"
name: "catmandu-fix-index"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-index/"
description: "Catmandu::Fix::index – Find all positions of a (sub)string in a field"
---

<p>Catmandu::Fix::index – Find all positions of a (sub)string in a field</p> <h2>SYNOPSIS</h2>
<pre><code>   # On strings, search the occurence of a character in a string
   # word =&gt; "abcde"
   index(word,'c')                   # word =&gt; 2
   index(word,'x')                   # word =&gt; -1
   # word =&gt; "abccde"
   index(word,'c', multiple:1)       # word =&gt; [2,3]
   # word =&gt; [a,b,bba] , loop over all word(s) with the '*'
   index(word.*,'a')                 # word -&gt; [0,-1,2]
   # On arrays, search the occurence of a word in an array
   # words =&gt; ["foo","bar","foo"]
   index(words,'bar')                # words =&gt; 1
   index(words,'foo', multiple: 1)   # words =&gt; [0,2]</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

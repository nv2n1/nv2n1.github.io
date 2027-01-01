---
title: "Catmandu::Fix::retain(3)"
name: "catmandu-fix-retain"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-retain/"
description: "Catmandu::Fix::retain – delete everything except the paths given"
---

<p>Catmandu::Fix::retain – delete everything except the paths given</p> <h2>SYNOPSIS</h2>
<pre><code>   # Keep the field _id , name , title
   retain(_id , name, title)
   # Delete everything except foo.bar 
   #   {bar =&gt; { x =&gt; 1} , foo =&gt; {bar =&gt; 1, y =&gt; 2}}
   # to
   #   {foo =&gt; {bar =&gt; 1}}
   retain(foo.bar)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>

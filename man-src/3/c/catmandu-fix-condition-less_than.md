---
title: "Catmandu::Fix::Condition::less_than(3)"
name: "catmandu-fix-condition-less_than"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-less_than/"
description: "Catmandu::Fix::Condition::less_than – Excute fixes when a field is less than a value"
---

<p>Catmandu::Fix::Condition::less_than – Excute fixes when a field is less than a value</p> <h2>SYNOPSIS</h2>
<pre><code>   # less_than(X,Y) is true when X &lt; Y
   if less_than('year','2018')
    add_field('my.funny.title','true')
   end
   # less_than on arrays checks if all values are X &lt; Y
   if less_than('years.*','2018')
     add_field('my.funny.title','true')
   end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix::Condition::greater_than</p>

---
title: "Catmandu::Fix::Condition::greater_than(3)"
name: "catmandu-fix-condition-greater_than"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-greater_than/"
description: "Catmandu::Fix::Condition::greater_than – Execute fixes when a field is greater than a value"
---

<p>Catmandu::Fix::Condition::greater_than – Execute fixes when a field is greater than a value</p> <h2>SYNOPSIS</h2>
<pre><code>   # greater_than(X,Y) is true when X &gt; Y
   if greater_than('year','2018')
    add_field('my.funny.title','true')
   end
   # greater_than on arrays checks if all values are X &gt; Y
   if greater_than('years.*','2018')
     add_field('my.funny.title','true')
   end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix::Condition::less_than</p>

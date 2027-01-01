---
title: "Catmandu::Fix::Condition::all_equal(3)"
name: "catmandu-fix-condition-all_equal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-all_equal/"
description: "Catmandu::Fix::Condition::all_equal – Execute fixes when all path values equal a string value"
---

<p>Catmandu::Fix::Condition::all_equal – Execute fixes when all path values equal a string value</p> <h2>DESCRIPTION</h2>
<p>This fix is meant as an simple alternative to Catmandu::Fix::Condition::all_match. No regular expressions are involved. String are compared using the regular operator 'eq'.</p> <h2>SYNOPSIS</h2>
<pre><code>   # all_equal(X,Y) is true when value of X == 'Y'
   if all_equal('year','2018')
    add_field('my.funny.title','true')
   end
   # all_equal(X,Y) is false when value of X == 'Ya'</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix , Catmandu::Fix::Condition::any_equal</p>

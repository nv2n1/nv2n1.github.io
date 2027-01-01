---
title: "Catmandu::Fix::Condition::any_equal(3)"
name: "catmandu-fix-condition-any_equal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-any_equal/"
description: "Catmandu::Fix::Condition::any_equal – Execute fixes when at least one of the path values equal a string value"
---

<p>Catmandu::Fix::Condition::any_equal – Execute fixes when at least one of the path values equal a string value</p> <h2>DESCRIPTION</h2>
<p>This fix is meant as an simple alternative to Catmandu::Fix::Condition::any_match. No regular expressions are involved. String are compared using the regular operator 'eq'.</p> <h2>SYNOPSIS</h2>
<pre><code>   # any_equal(X,Y) is true when at least one value of the array X equals 'Y'
   if any_equal('years.*','2018')
    add_field('my.funny.title','true')
   end
   # any_equal(X,Y) is false when none of the values of X equal 'Y'</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix , Catmandu::Fix::Condition::all_equal</p>

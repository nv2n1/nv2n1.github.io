---
title: "Catmandu::Fix::Bind::iterate(3)"
name: "catmandu-fix-bind-iterate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-iterate/"
description: "Catmandu::Fix::Bind::iterate – a binder iterates fixes in a loop"
---

<p>Catmandu::Fix::Bind::iterate – a binder iterates fixes in a loop</p> <h2>SYNOPSIS</h2>
<pre><code>     # Create:
     #   numbers = [1,2,3,4,5,6,7,8,9,10]
     do iterate(start:1, end: 10, step: 1, var: i)
        copy_field(i,numbers.$append)
     end</code></pre><h2>DESCRIPTION</h2>
<p>The list binder will iterate over all the elements in a list and fixes the values in context of that list.</p> <h2>CONFIGURATION</h2> <h3>start</h3>
<p>Start value of the iterator.</p> <h3>end</h3>
<p>End value of the iterator.</p> <h3>step</h3>
<p>Increase the interator with this value for every step.</p>
<p><i>var</i></p>
<p>Optional variable holding the value of the current step</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind , Catmandu::Fix::list , Catmandu::Fix::with ,</p>

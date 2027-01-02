---
title: "Catmandu::Fix::Condition::marc_has(3)"
name: "catmandu-fix-condition-marc_has"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-marc_has/"
description: "Catmandu::Fix::Condition::marc_has – Test if a MARC (sub)field exists"
---

<p>Catmandu::Fix::Condition::marc_has – Test if a MARC (sub)field exists</p> <h2>SYNOPSIS</h2>
<pre><code>   # marc_has(MARC_PATH)
   unless marc_has('245')
        add_field('error.$append','no 245 value!')
   end</code></pre><h2>DESCRIPTION</h2>
<p>Evaluate the enclosing fixes only if the MARC (sub)field exists.</p> <h2>METHODS</h2> <h3>marc_has(MARC_PATH)</h3>
<p>Evaluates to true when the MARC_PATH values exists, false otherwise.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::marc_has_many</p>

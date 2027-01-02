---
title: "Catmandu::Fix::Condition::marc_has_many(3)"
name: "catmandu-fix-condition-marc_has_many"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-marc_has_many/"
description: "Catmandu::Fix::Condition::marc_has_many – Test if a MARC has more than one (sub)field"
---

<p>Catmandu::Fix::Condition::marc_has_many – Test if a MARC has more than one (sub)field</p> <h2>SYNOPSIS</h2>
<pre><code>   # marc_has_many(MARC_PATH)
   if marc_has_many('245')
        add_field('error.$append','more than one 245!')
   end</code></pre><h2>DESCRIPTION</h2>
<p>Evaluate the enclosing fixes only if the MARC has more than one (sub)field.</p> <h2>METHODS</h2> <h3>marc_has_many(MARC_PATH)</h3>
<p>Evaluates to true when the MARC has more than one (sub)field, false otherwise.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::marc_has</p>

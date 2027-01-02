---
title: "Catmandu::Fix::Condition::marc_spec_has(3)"
name: "catmandu-fix-condition-marc_spec_has"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-marc_spec_has/"
description: "Catmandu::Fix::Condition::marc_spec_has – Test if a MARCspec references data"
---

<p>Catmandu::Fix::Condition::marc_spec_has – Test if a MARCspec references data</p> <h2>SYNOPSIS</h2>
<pre><code>   # marc_spec_has(MARCspec)
   unless marc_spec_has('LDR{/6=\a}{/7=\a|/7=\c|/7=\d|/7=\m}')
        set_field('type','Book')
   end</code></pre><h2>DESCRIPTION</h2>
<p>Evaluate the enclosing fixes only if the MARCspec does reference data.</p>
<p>Does the same like marc_has but uses MARCspec - A common MARC record path language.</p>
<p>See MARCspec - A common MARC record path language &lt;http://marcspec.github.io/MARCspec/&gt; for documentation on the path syntax.</p> <h2>METHODS</h2> <h3>marc_spec_has(MARCspec)</h3>
<p>Evaluates to true when the MARCspec references data, false otherwise.</p> <h2>SEE ALSO</h2>
<ul> <li>Catmandu::Fix::marc_has</li> <li>Catmandu::Fix::marc_match</li> <li>Catmandu::Fix::marc_has_many</li>
</ul>

---
title: "PDF::FromHTML::Template::Container::Loop(3)"
name: "pdf-fromhtml-template-container-loop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-loop/"
description: "PDF::FromHTML::Template::Container::Loop – Provide a looping construct"
---

<p>PDF::FromHTML::Template::Container::Loop – Provide a looping construct</p> <h2>NODE NAME</h2>
<p>LOOP</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>NAME - the name of a parameter that points to an array of hashes.</dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>FOOTER - indicates where to pagebreak</p> <h2>USAGE</h2>
<pre>  &lt;loop name=&quot;LOOPY&quot;&gt;
    ... Children here ...
  &lt;/loop&gt;
</pre>
<p>The children tags will have access to the values specified in LOOPY, as well as the parameters specified outside.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>HTML::Template, FOOTER</p>

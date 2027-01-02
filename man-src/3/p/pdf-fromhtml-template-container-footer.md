---
title: "PDF::FromHTML::Template::Container::Footer(3)"
name: "pdf-fromhtml-template-container-footer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-footer/"
description: "PDF::FromHTML::Template::Container::Footer – Provide footer text and to specify where the footer starts, for looping"
---

<p>PDF::FromHTML::Template::Container::Footer – Provide footer text and to specify where the footer starts, for looping</p> <h2>NODE NAME</h2>
<p>FOOTER</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container::Margin</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>FOOTER_HEIGHT - the amount reserved for the footer from the bottom of the page.</dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Indicates to LOOP tags where to pagebreak.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;pagedef&gt;
    ... Stuff here ...
    &lt;footer footer_height=&quot;1i&quot;&gt;
      ... Children here will render on every page ...
    &lt;/footer&gt;
  &lt;/pagedef&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>ALWAYS, HEADER, LOOP</p>

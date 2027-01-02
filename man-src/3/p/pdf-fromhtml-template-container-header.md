---
title: "PDF::FromHTML::Template::Container::Header(3)"
name: "pdf-fromhtml-template-container-header"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-header/"
description: "PDF::FromHTML::Template::Container::Header – Provide header text and to specify where the header starts, for looping."
---

<p>PDF::FromHTML::Template::Container::Header – Provide header text and to specify where the header starts, for looping.</p> <h2>NODE NAME</h2>
<p>HEADER</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container::Margin</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>HEADER_HEIGHT - the amount reserved for the header from the bottom of the page.</dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Indicates to the PAGEDEF tag where all children may start rendering.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;pagedef&gt;
    &lt;header header_height=&quot;1i&quot;&gt;
      ... Children here will render on every page ...
    &lt;/header&gt;
    ... Stuff here ...
  &lt;/pagedef&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>ALWAYS, FOOTER, PAGEDEF</p>

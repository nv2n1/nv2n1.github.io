---
title: "PDF::FromHTML::Template::Container::Always(3)"
name: "pdf-fromhtml-template-container-always"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-always/"
description: "PDF::FromHTML::Template::Container::Always – Any child of this node will always render on every page"
---

<p>PDF::FromHTML::Template::Container::Always – Any child of this node will always render on every page</p> <h2>DESCRIPTION</h2>
<p>To require that any child of this node will always render on every page. Normally, a node will not render on a given page if a node before it has triggered a pagebreak. ALWAYS nodes will always render on every page.</p>
<p>Primarily, this is used as a base class for HEADER and FOOTER. However, you might want something to always render on every page outside the header and footer areas. For example, a watermark.</p> <h2>NODE NAME</h2>
<p>ALWAYS</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>PDF::FromHTML::Template::Container::Margin</p>
<p>PDF::FromHTML::Template::Container::Header PDF::FromHTML::Template::Container::Footer</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;always&gt;
    ... Children will render on every page ...
  &lt;/always&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>HEADER, FOOTER</p>

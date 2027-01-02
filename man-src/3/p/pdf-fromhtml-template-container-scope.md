---
title: "PDF::FromHTML::Template::Container::Scope(3)"
name: "pdf-fromhtml-template-container-scope"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-scope/"
description: "PDF::FromHTML::Template::Container::Scope – Provide scoping for children"
---

<p>PDF::FromHTML::Template::Container::Scope – Provide scoping for children</p> <h2>NODE NAME</h2>
<p>SCOPE</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;scope w=&quot;100%&quot;&gt;
    &lt;row h=&quot;18&quot;&gt;
      &lt;textbox text=&quot;Hello, world&quot;/&gt;
    &lt;/row&gt;
    &lt;row h=&quot;8&quot;&gt;
      &lt;textbox text=&quot;Goodbye, world&quot;/&gt;
    &lt;/row&gt;
  &lt;/scope&gt;
</pre>
<p>If you have a number of nodes that share common attribute values, but don't have a common parent, provide them with a no-op parent that allows consolidation of attribute specification.</p>
<p>In the above example, the two textbox nodes will inherit the W attribute from the scope tag.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>

---
title: "PDF::FromHTML::Template::Element::Var(3)"
name: "pdf-fromhtml-template-element-var"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-element-var/"
description: "PDF::FromHTML::Template::Element::Var – To provide variable support"
---

<p>PDF::FromHTML::Template::Element::Var – To provide variable support</p> <h2>NODE NAME</h2>
<p>VAR</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Element</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>NAME This is the name of the parameter to substitute</dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;var name=&quot;SomeParam&quot;/&gt;
</pre> <h2>NOTE</h2>
<p>In most cases, the use of VAR is unnecessary as the nodes all have the ability to use the $-notation for variablized attributes. For example, the filename for IMAGE or the text for TEXTBOX can be specified by the appropriate attribute.</p>
<p>However, the node is not provided solely for backwards compatibility. There are some situations where the attribute $-notation is inadequate and a VAR node is required. (q.v. TEXTBOX for an example)</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>TEXTBOX, IMAGE</p>

---
title: "PDF::FromHTML::Template::Element::Bookmark(3)"
name: "pdf-fromhtml-template-element-bookmark"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-element-bookmark/"
description: "PDF::FromHTML::Template::Element::Bookmark – Creates a bookmark in the resultant PDF"
---

<p>PDF::FromHTML::Template::Element::Bookmark – Creates a bookmark in the resultant PDF</p> <h2>NODE NAME</h2>
<p>BOOKMARK</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Element</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>Text and &amp;lt;VAR&amp;gt; nodes. The text contained will be the location of the bookmark.</p> <h2>AFFECTS</h2>
<p>Resultant PDF</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;bookmark text=&quot;Some Bookmark&quot;/&gt;
</pre>
<p>That now adds a bookmark for that spot to the PDF, called &quot;Some Bookmark&quot;.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>

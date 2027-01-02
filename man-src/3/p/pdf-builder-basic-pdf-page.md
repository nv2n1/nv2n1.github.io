---
title: "PDF::Builder::Basic::PDF::Page(3)"
name: "pdf-builder-basic-pdf-page"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-page/"
description: "PDF::Builder::Basic::PDF::Page – Represents a PDF page"
---

<p>PDF::Builder::Basic::PDF::Page – Represents a PDF page</p>
<p>Inherits from PDF::Builder::Basic::PDF::Pages</p> <h2>DESCRIPTION</h2>
<p>Represents a page of output in PDF. It also keeps track of the content stream, any resources (such as fonts) being switched, etc.</p>
<p>Page inherits from Pages due to a number of shared methods. They are really structurally quite different.</p> <h2>INSTANCE VARIABLES</h2>
<p>A page has various working variables:</p>
<dl> 
<dt>' curstrm'</dt> 
<dd>The currently open stream</dd>
</dl> <h2>METHODS</h2> <h3>new</h3>
<pre>    PDF::Builder::Basic::PDF::Page-&gt;new($pdf, $parent, $index)
</pre>

<p>Creates a new page based on a pages object (perhaps the root object).</p><p>The page is also added to the parent at this point, so pages are ordered in a PDF document in the order in which they are created rather than in the order they are closed.</p>
<p>Only the essential elements in the page dictionary are created here, all others are either optional or can be inherited.</p>
<p>The optional index value indicates the index in the parent list that this page should be inserted (so that new pages need not be appended)</p> <h3>ship_out</h3>
<pre>    $p-&gt;ship_out($pdf)
</pre>

<p>Ships the page out to the given output file context</p>

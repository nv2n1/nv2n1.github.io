---
title: "Text::PDF::Page(3)"
name: "text-pdf-page"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-page/"
description: "Text::PDF::Page – Represents a PDF page, inherits from Text::PDF::Pages"
---

<p>Text::PDF::Page – Represents a PDF page, inherits from Text::PDF::Pages</p> <h2>DESCRIPTION</h2>
<p>Represents a page of output in PDF. It also keeps track of the content stream, any resources (such as fonts) being switched, etc.</p>
<p>Page inherits from Pages due to a number of shared methods. They are really structurally quite different.</p> <h2>INSTANCE VARIABLES</h2>
<p>A page has various working variables:</p>
<dl> 
<dt>curstrm</dt> 
<dd>The currently open stream</dd>
</dl> <h2>METHODS</h2> <h3>Text::PDF::Page-&gt;new($pdf, $parent, $index)</h3>
<p>Creates a new page based on a pages object (perhaps the root object).</p>
<p>The page is also added to the parent at this point, so pages are ordered in a PDF document in the order in which they are created rather than in the order they are closed.</p>
<p>Only the essential elements in the page dictionary are created here, all others are either optional or can be inherited.</p>
<p>The optional index value indicates the index in the parent list that this page should be inserted (so that new pages need not be appended)</p> <h3>$p-&gt;add($str)</h3>
<p>Adds the string to the currently active stream for this page. If no stream exists, then one is created and added to the list of streams for this page.</p>
<p>The slightly cryptic name is an aim to keep it short given the number of times people are likely to have to type it.</p> <h3>$p-&gt;ship_out($pdf)</h3>
<p>Ships the page out to the given output file context</p>

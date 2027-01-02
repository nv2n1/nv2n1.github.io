---
title: "PDF::FromHTML::Template::Container::PageDef(3)"
name: "pdf-fromhtml-template-container-pagedef"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-container-pagedef/"
description: "PDF::FromHTML::Template::Container::PageDef – Provide the page definition for a given page"
---

<p>PDF::FromHTML::Template::Container::PageDef – Provide the page definition for <br/> a given page</p> <h2>NODE NAME</h2>
<p>PAGEDEF</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Container</p> <h2>ATTRIBUTES</h2>
<ul> <li>MARGINS / LEFT_MARGIN / RIGHT_MARGIN - This determines any space kept empty on the left and right margins. MARGINS is a shortcut for specifying both the left and right margins to the same value.</li> <li>PAGE_HEIGHT / PAGE_WIDTH - the height and width of the paper you want this pagedef to render to. If both are not specified, the value in PAGESIZE will be used.</li> <li>PAGESIZE - This is the paper size you want this pagedef to render to. Choices are: Letter, Legal, A0, A1, A2, A3, and A4. This attribute will only be used if PAGE_HEIGHT and PAGE_WIDTH are not set.</li> <li>LANDSCAPE - The default orientation is portrait. If LANDSCAPE is set to a true value, then PAGE_HEIGHT and PAGE_WIDTH will be swapped.</li> <li>NOPAGENUMBER - If this is set to a true value, then this pagedef will not increment the __PAGE__ parameter. Useful for title pages and the like.</li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;pagedef pagesize=&quot;Legal&quot; landscape=&quot;1&quot;&gt;
    ... Children will render to a Legal-sized paper in landscape orientation ...
  &lt;/pagedef&gt;
</pre> <h2>NOTE</h2>
<p>It is very possible, and often useful, to have more than one pagedef in a given template. Also, the PAGEDEF does not have to be the direct child of the PDFTEMPLATE node. It is sometimes useful to have something like:</p>

<pre>  &lt;pdftemplate&gt;
    &lt;loop name=&quot;PAGEDEFS&quot;&gt;
      &lt;pagedef
        pagesize=&quot;$PaperSize&quot;
        landscape=&quot;$Orientation&quot;
        nopagenumber=&quot;$TitlePage&quot;
      &gt;
        ... Children here ...
      &lt;/pagedef&gt;
    &lt;/loop&gt;
  &lt;/pdftemplate&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>

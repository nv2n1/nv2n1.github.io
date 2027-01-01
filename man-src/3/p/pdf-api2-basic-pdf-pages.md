---
title: "PDF::API2::Basic::PDF::Pages(3)"
name: "pdf-api2-basic-pdf-pages"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-basic-pdf-pages/"
description: "PDF::API2::Basic::PDF::Pages – Low-level page tree object"
---

<p>PDF::API2::Basic::PDF::Pages – Low-level page tree object</p> <h2>DESCRIPTION</h2>
<p>A Pages object is the parent to other pages objects or to page objects themselves.</p> <h2>METHODS</h2> <h3>PDF::API2::Basic::PDF::Pages-&gt;new($pdf, $parent)</h3>
<p>This creates a new Pages object in a PDF. Notice that $parent here is not the file context for the object but the parent pages object for this pages. If we are using this class to create a root node, then $parent should point to the file context, which is identified by not having a Type of Pages. $pdf is the file object (or a reference to an array of file objects) in which to create the new Pages object.</p> <h3>$p-&gt;find_page($page_number)</h3>
<p>Returns the given page, using the page count values in the pages tree. Pages start at 0.</p> <h3>$p-&gt;add_page($page, $page_number)</h3>
<p>Inserts the page before the given $page_number. $page_number can be negative to count from the END of the document. -1 is after the last page. Likewise $page_number can be greater than the number of pages currently in the document, to append.</p> <h3>@objects = $p-&gt;<b>get_pages()</b></h3>
<p>Returns a list of page objects in the document in page order</p> <h3>$p-&gt;find_prop($key)</h3>
<p>Searches up through the inheritance tree to find a property.</p> <h3>$p-&gt;add_font($pdf, $font)</h3>
<p>Creates or edits the resource dictionary at this level in the hierarchy. If the font is already supported even through the hierarchy, then it is not added.</p> <h3>$p-&gt;bbox($xmin, $ymin, $xmax, $ymax, [$param])</h3>
<p>Specifies the bounding box for this and all child pages. If the values are identical to those inherited then no change is made. $param specifies the attribute name so that other 'bounding box'es can be set with this method.</p> <h3>$p-&gt;proc_set(@entries)</h3>
<p>Ensures that the current resource contains all the entries in the proc_sets listed. If necessary it creates a local resource dictionary to achieve this.</p> <h3>$p-&gt;get_top</h3>
<p>Returns the top of the pages tree</p>

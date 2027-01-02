---
title: "PDF::Builder::Basic::PDF::Pages(3)"
name: "pdf-builder-basic-pdf-pages"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-basic-pdf-pages/"
description: "PDF::Builder::Basic::PDF::Pages – PDF pages hierarchical element"
---

<p>PDF::Builder::Basic::PDF::Pages – PDF pages hierarchical element</p>
<p>Inherits from PDF::Builder::Basic::PDF::Dict</p> <h2>DESCRIPTION</h2>
<p>A Pages object is the parent to other pages objects or to page objects themselves.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    PDF::Builder::Basic::PDF::Pages-&gt;new($pdf, $parent)
</pre>

<p>This creates a new Pages object in a PDF. Notice that the $parent here is not the file context for the object, but the parent pages object for these pages. If we are using this class to create a root node, $parent should point to the file context, which is identified by <i>not</i> having a Type of <i>Pages</i>. $pdf is the file object (or a reference to an array of <i>one</i> file object [3.016 and later, or multiple file objects earlier]) in which to create the new Pages object.</p> <h3>find_page</h3>
<pre>    $p-&gt;find_page($page_number)
</pre>

<p>Returns the given page, using the page count values in the pages tree. Pages start at 0.</p> <h3>add_page</h3>
<pre>    $p-&gt;add_page($page, $page_number)
</pre>

<p>Inserts the page before the given $page_number. $page_number can be negative to count backwards from the END of the document. -1 is after the last page. Likewise $page_number can be greater than the number of pages currently in the document, to append.</p><p>This method only guarantees to provide a reasonable pages tree if pages are appended or prepended to the document. Pages inserted in the middle of the document may simply be inserted in the appropriate leaf in the pages tree without adding any new branches or leaves, leaving it unbalanced (slower performance, but still usable).</p> <h3>get_pages</h3>
<pre>    @objects = $p-&gt;get_pages()
</pre>

<p>Returns a list of page objects in the document, in page order.</p> <h3>find_prop</h3>
<pre>    $p-&gt;find_prop($key)
</pre>

<p>Searches up through the inheritance tree to find a property (key).</p> <h3>add_font</h3>
<pre>    $p-&gt;add_font($pdf, $font)
</pre>

<p>Creates or edits the resource dictionary at this level in the hierarchy. If the font is already supported, even through the hierarchy, then it is not added.</p><p><b>CAUTION:</b> if this method was used in older releases, the code may have swapped the order of $pdf and $font, requiring ad hoc swapping of parameters in user code, contrary to the POD definition above. Now the code matches the documentation.</p> <h3>bbox</h3>
<pre>    $p-&gt;bbox($xmin,$ymin, $xmax,$ymax, $param)
    $p-&gt;bbox($xmin,$ymin, $xmax,$ymax)
</pre>

<p>Specifies the bounding box for this and all child pages. If the values are identical to those inherited, no change is made. $param specifies the attribute name so that other 'bounding box'es can be set with this method.</p> <h3>proc_set</h3>
<pre>    $p-&gt;proc_set(@entries)
</pre>

<p>Ensures that the current resource contains all the entries in the proc_sets listed. If necessary, it creates a local resource dictionary to achieve this.</p> <h3>get_top</h3>
<pre>    $p-&gt;get_top()
</pre>

<p>Returns the top of the pages tree.</p>

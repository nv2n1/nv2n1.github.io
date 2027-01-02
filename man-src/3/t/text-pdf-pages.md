---
title: "Text::PDF::Pages(3)"
name: "text-pdf-pages"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-pdf-pages/"
description: "Text::PDF::Pages – a PDF pages hierarchical element. Inherits from Text::PDF::Dict"
---

<p>Text::PDF::Pages – a PDF pages hierarchical element. Inherits from Text::PDF::Dict</p> <h2>DESCRIPTION</h2>
<p>A Pages object is the parent to other pages objects or to page objects themselves.</p> <h2>METHODS</h2> <h3>Text::PDF::Pages-&gt;new($pdfs,$parent)</h3>
<p>This creates a new Pages object. Notice that $parent here is not the file context for the object but the parent pages object for this pages. If we are using this class to create a root node, then $parent should point to the file context, which is identified by not having a Type of Pages. $pdfs is the file object (or objects) in which to create the new Pages object.</p> <h3>$p-&gt;out_obj($isnew)</h3>
<p>Tells all the files that this thing is destined for that they should output this object come time to output. If this object has no parent, then it must be the root. So set as the root for the files in question and tell it to be output too. If $isnew is set, then call new_obj rather than out_obj to create as a new object in the file.</p> <h3>$p-&gt;find_page($pnum)</h3>
<p>Returns the given page, using the page count values in the pages tree. Pages start at 0.</p> <h3>$p-&gt;add_page($page, $pnum)</h3>
<p>Inserts the page before the given $pnum. $pnum can be -ve to count from the END of the document. -1 is after the last page. Likewise $pnum can be greater than the number of pages currently in the document, to append.</p>
<p>This method only guarantees to provide a reasonable pages tree if pages are appended or prepended to the document. Pages inserted in the middle of the document may simply be inserted in the appropriate leaf in the pages tree without adding any new branches or leaves. To tidy up such a mess, it is best to call $p-&gt;rebuild_tree to rebuild the pages tree into something efficient.</p> <h3>$root_pages = $p-&gt;rebuild_tree([@pglist])</h3>
<p>Rebuilds the pages tree to make a nice balanced tree that conforms to Adobe recommendations. If passed a pglist then the tree is built for that list of pages. No check is made of whether the pglist contains pages.</p>
<p>Returns the top of the tree for insertion in the root object.</p> <h3>@pglist = $p-&gt;get_pages</h3>
<p>Returns a list of page objects in the document in page order</p> <h3>$p-&gt;find_prop($key)</h3>
<p>Searches up through the inheritance tree to find a property.</p> <h3>$p-&gt;add_font($pdf, $font)</h3>
<p>Creates or edits the resource dictionary at this level in the hierarchy. If the font is already supported even through the hierarchy, then it is not added.</p> <h3>$p-&gt;bbox($xmin, $ymin, $xmax, $ymax, [$param])</h3>
<p>Specifies the bounding box for this and all child pages. If the values are identical to those inherited then no change is made. $param specifies the attribute name so that other 'bounding box'es can be set with this method.</p> <h3>$p-&gt;proc_set(@entries)</h3>
<p>Ensures that the current resource contains all the entries in the proc_sets listed. If necessary it creates a local resource dictionary to achieve this.</p> <h3>$p-&gt;get_top</h3>
<p>Returns the top of the pages tree</p>

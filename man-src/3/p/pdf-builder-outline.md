---
title: "PDF::Builder::Outline(3)"
name: "pdf-builder-outline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-outline/"
description: "PDF::Builder::Outline – Manage PDF outlines (a.k.a. bookmarks)"
---

<p>PDF::Builder::Outline – Manage PDF outlines (a.k.a. bookmarks)</p>
<p>Inherits from PDF::Builder::Basic::PDF::Dict</p> <h2>SYNOPSIS</h2>
<pre><code>    # Get/create the top-level outline tree
    my $outlines = $pdf-&gt;outline();
    # Add an entry
    my $item = $outlines-&gt;outline();
    $item-&gt;title('First Page');
    $item-&gt;dest($pdf-&gt;open_page(1), fit-def);</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre>    $outline = PDF::Builder::Outline-&gt;new($api, $parent)
    $outline = PDF::Builder::Outline-&gt;new($api)
</pre>

<p>Returns a new outline object (called from $outlines-&gt;<b>outline()</b>).</p><p>By default, if $parent is omitted, the new bookmark is placed at the end of any existing list of bookmarks. Otherwise, it becomes the child of the $parent bookmark.</p> <h3>Examine the Outline Tree</h3>
<p><i>has_children</i></p>

<pre>    $boolean = $outline-&gt;has_children()
</pre>

<p>Return true if the current outline item has children (child items).</p>
<p><i>count</i></p>

<pre>    $integer = $outline-&gt;count()
</pre>

<p>Return the number of descendants that are visible when the current outline item is open (expanded).</p>
<p><i>first</i></p>

<pre>    $child = $outline-&gt;first()
</pre>

<p>Return the first child of the current outline level, if one exists.</p>
<p><i>last</i></p>

<pre>    $child = $outline-&gt;last()
</pre>

<p>Return the last child of the current outline level, if one exists.</p>
<p><i>parent</i></p>

<pre>    $parent = $outline-&gt;parent()
</pre>

<p>Return the parent of the current item, if not at the top level of the outline tree.</p>
<p><i>prev</i></p>

<pre>    $sibling = $outline-&gt;prev() # Get
    $sibling = $outline-&gt;prev(outline_obj) # Set
</pre>

<p>Return the previous item of the current level of the outline tree (&quot;undef&quot; if already at the first item).</p>
<p><i>next</i></p>

<pre>    $sibling = $outline-&gt;next() # Get
    $sibling = $outline-&gt;next(outline_obj) # Set
</pre>

<p>Return the next item of the current level of the outline tree (&quot;undef&quot; if already at the last item).</p> <h3>Modify the Outline Tree</h3>
<p><i>outline</i></p>

<pre>    $child_outline = $parent_outline-&gt;outline()
</pre>

<p>Returns a new sub-outline (nested outline) added at the end of the $parent_outline's children. If there are no existing children, create the first one.</p>
<p><i>insert_after</i></p>

<pre>    $sibling = $outline-&gt;insert_after()
</pre>

<p>Add an outline item immediately following the $outline item.</p>
<p><i>insert_before</i></p>

<pre>    $sibling = $outline-&gt;insert_before()
</pre>

<p>Add an outline item immediately preceding the $outline item.</p>
<p><i>delete</i></p>

<pre>    $outline-&gt;delete()
</pre>

<p>Remove the current outline item from the outline tree. If the item has any children, they will effectively be deleted as well, since they will no longer be linked.</p>
<p><i>is_open</i></p>

<pre>    $boolean = $outline-&gt;is_open() # Get
    $outline = $outline-&gt;is_open($boolean) # Set
</pre>

<p>Get/set whether the outline is expanded (open) or collapsed (closed). $boolean is 0/false to close (collapse) the outline (hide its children), or 1/true to open (expand) it (make its children visible).</p>
<p><i>open</i></p>

<pre>    $outline-&gt;open()
</pre>

<p>Set the status of the outline to open (i.e., expanded).</p><p>This is an <b>alternate</b> method to using is_open(true).</p> <p><i>closed</i></p>

<pre>    $outline-&gt;closed()
</pre>

<p>Set the status of the outline to closed (i.e., collapsed).</p><p>This is an <b>alternate</b> method to using is_open(false).</p> <h3>Set Outline Attributes</h3>
<p><i>title</i></p>

<pre>    $title = $outline-&gt;title() # Get
    $outline = $outline-&gt;title($text) # Set
</pre>

<p>Get/set the title of the outline item.</p>
<p><i>dest</i></p>

<pre>    $outline-&gt;dest($page_object, %position)
    $outline-&gt;dest($page_object)
</pre>

<p>Sets the destination page and optional position of the outline.</p><p>%position can be any of those listed in &quot;Page Fit Options&quot; in PDF::Builder::Docs.</p>
<p>&quot;xyz&quot; is the <b>default</b> fit setting, with position (left and top) and zoom the same as the calling page's.</p>

<pre>    $outline-&gt;dest($name, %position)
    $outline-&gt;dest($name)
</pre>
<p>Connect the Outline to a &quot;Named Destination&quot; defined elsewhere, and optional positioning as described above.</p>
<p>Note that PDF::Builder's dest() is <b>not</b> the same (i.e., an alias) as PDF::API2's destination(). The argument lists are quite different.</p> <h3>Destination targets</h3>
<p><i>uri, url</i></p>

<pre>    $outline-&gt;uri($url)
</pre>

<p>Defines the outline as launch-url with url $url, typically a web page.</p><p><b>Alternate name:</b> &quot;url&quot;</p>
<p>Either &quot;uri&quot; or &quot;url&quot; may be used; &quot;uri&quot; is for compatibility with PDF::API2.</p> <p><i>launch, file</i></p>

<pre>    $outline-&gt;launch($file)
</pre>

<p>Defines the outline as launch-file with filepath $file. This is typically a local application or file.</p><p><b>Alternate name:</b> &quot;file&quot;</p>
<p>Either &quot;launch&quot; or &quot;file&quot; may be used; &quot;launch&quot; is for compatibility with PDF::API2.</p> <p><i>pdf, pdf_file, pdfile</i></p>

<pre>    $outline-&gt;pdf($pdffile, $page_number, %position, %args)
    $outline-&gt;pdf($pdffile, $page_number)
</pre>

<p>Defines the destination of the outline as a PDF-file with filepath $pdffile, on page $pagenum (default 0), and position %position (same as <b>dest()</b>).</p><p><b>Alternate names:</b> &quot;pdf_file&quot; and &quot;pdfile&quot;</p>
<p>Either &quot;pdf&quot; or &quot;pdf_file&quot; (or the older &quot;pdfile&quot;) may be used; &quot;pdf&quot; is for compatibility with PDF::API2.</p>

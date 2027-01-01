---
title: "PDF::API2::Outline(3)"
name: "pdf-api2-outline"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-outline/"
description: "PDF::API2::Outline – Manage PDF outlines (a.k.a. bookmarks)"
---

<p>PDF::API2::Outline – Manage PDF outlines (a.k.a. bookmarks)</p> <h2>SYNOPSIS</h2>
<pre><code>    # Get/create the top-level outline tree
    my $outline = $pdf-&gt;outline();
    # Add an entry
    my $item = $outline-&gt;outline();
    $item-&gt;title('First Page');
    $item-&gt;destination($pdf-&gt;open_page(1));</code></pre><h2>METHODS</h2> <h3>Examine the Outline Tree</h3>
<p><i>has_children</i></p>

<pre>    my $boolean = $outline-&gt;has_children();
</pre>
<p>Return true if the current outline item has child items.</p>
<p><i>count</i></p>

<pre>    my $integer = $outline-&gt;count();
</pre>
<p>Return the number of descendants that are visible when the current outline item is open (expanded).</p>
<p><i>first</i></p>

<pre>    my $child = $outline-&gt;first();
</pre>
<p>Return the first child of the current outline level, if one exists.</p>
<p><i>last</i></p>

<pre>    my $child = $outline-&gt;last();
</pre>
<p>Return the last child of the current outline level, if one exists.</p>
<p><i>parent</i></p>

<pre>    my $parent = $outline-&gt;parent();
</pre>
<p>Return the parent of the current item, if not at the top level of the outline tree.</p>
<p><i>prev</i></p>

<pre>    my $sibling = $outline-&gt;prev();
</pre>
<p>Return the previous item of the current level of the outline tree.</p>
<p><i>next</i></p>

<pre>    my $sibling = $outline-&gt;next();
</pre>
<p>Return the next item of the current level of the outline tree.</p> <h3>Modify the Outline Tree</h3>
<p><i>outline</i></p>

<pre>    my $child = $outline-&gt;outline();
</pre>
<p>Add an outline item at the end of the current outline's list of children.</p>
<p><i>insert_after</i></p>

<pre>    my $sibling = $outline-&gt;insert_after();
</pre>
<p>Add an outline item immediately following the current item.</p>
<p><i>insert_before</i></p>

<pre>    $sibling = $outline-&gt;insert_before();
</pre>
<p>Add an outline item immediately preceding the current item.</p>
<p><i>delete</i></p>

<pre>    $outline-&gt;delete();
</pre>
<p>Remove the current outline item from the outline tree. If the item has any children, they will effectively be deleted as well since they will no longer be linked.</p>
<p><i>is_open</i></p>

<pre>    # Get
    my $boolean = $outline-&gt;is_open();
    # Set
    my $outline = $outline-&gt;is_open($boolean);
</pre>
<p>Get/set whether the outline is expanded or collapsed.</p> <h3>Set Outline Attributes</h3>
<p><i>title</i></p>

<pre>    # Get
    my $title = $outline-&gt;title();
    # Set
    $outline = $outline-&gt;title($text);
</pre>
<p>Get/set the title of the outline item.</p>
<p><i>destination</i></p>

<pre>    $outline = $outline-&gt;destination($destination, $location, @args);
</pre>
<p>Set the destination page and optional position of the outline. $location and @args are as defined in &quot;destination&quot; in PDF::API2::NamedDestination.</p>
<p>$destination can optionally be the name of a named destination defined elsewhere.</p>
<p><i>uri</i></p>

<pre>    $outline = $outline-&gt;uri($uri);
</pre>
<p>Launch a URI -- typically a web page -- when the outline item is activated.</p>
<p><i>launch</i></p>

<pre>    $outline-&gt;launch($file);
</pre>
<p>Launch an application or file when the outline item is activated.</p>
<p><i>pdf</i></p>

<pre>    $outline = $outline-&gt;pdf($filename, $page_number, $location, @args);
</pre>
<p>Open another PDF file to a particular page number (first page is zero, which is also the default). The page can optionally be positioned at a particular location if $location and @args are set -- see &quot;destination&quot; in PDF::API2::NamedDestination for possible settings.</p>

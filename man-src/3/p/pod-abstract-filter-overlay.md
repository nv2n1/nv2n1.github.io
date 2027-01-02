---
title: "Pod::Abstract::Filter::overlay(3)"
name: "pod-abstract-filter-overlay"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-abstract-filter-overlay/"
description: "Pod::Abstract::Filter::overlay – Perform a method documentation overlay on a Pod document."
---

<p>Pod::Abstract::Filter::overlay – Perform a method documentation overlay on a Pod document.</p> <h2>USAGE</h2>
<p>Use the &quot;paf&quot; command to run this filter inline - for example:</p>

<pre> $ paf -p overlay sort summary Pod::Abstract::Filter::overlay
</pre>
<p>Produces</p>

<pre>  NAME
  METHODS
   \ =begin :overlay =overlay METHODS Some::Class::Or::File =end :overlay
    filter
    new
    param
    require_params
    run
  AUTHOR
  COPYRIGHT AND LICENSE
</pre> <h2>METHODS</h2> <h3>filter</h3>
<p>Inspects the source document for a begin/end block named &quot;:overlay&quot;. The overlay block will be inspected for &quot;=overlay&quot; commands, which should be structured like:</p>

<pre> =begin :overlay
 
 =overlay METHODS Some::Class::Or::File
 
 =end :overlay
</pre>
<p>Each overlay is processed in order. It will add any headings for the matched sections in the current document from the named source, for any heading that is not already present in the given section.</p>
<p>The main utility of this is to specify a superclass, so that all the methods that are not documented in your subclass become documented by the overlay. The &quot;sort&quot; filter makes a good follow up.</p>
<p>The start of overlaid sections will include:</p>

<pre> =for overlay from &lt;class-or-file&gt;
</pre>
<p>You can use these markers to set sections to be replaced by some other document, or to repeat an overlay on an already processed Pod file. Changes to existing marked sections are made in-place without changing document order.</p> <h2>AUTHOR</h2>
<p>Ben Lilburne &lt;bnej80@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2025 Ben Lilburne</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

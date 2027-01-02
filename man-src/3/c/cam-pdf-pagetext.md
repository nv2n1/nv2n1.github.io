---
title: "CAM::PDF::PageText(3)"
name: "cam-pdf-pagetext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-pagetext/"
description: "CAM::PDF::PageText – Extract text from PDF page tree"
---

<p>CAM::PDF::PageText – Extract text from PDF page tree</p> <h2>SYNOPSIS</h2>
<pre><code>   my $pdf = CAM::PDF-&gt;new($filename);
   my $pageone_tree = $pdf-&gt;getPageContentTree(1);
   print CAM::PDF::PageText-&gt;render($pageone_tree);</code></pre><h2>DESCRIPTION</h2>
<p>This module attempts to extract sequential text from a PDF page. This is not a robust process, as PDF text is graphically laid out in arbitrary order. This module uses a few heuristics to try to guess what text goes next to what other text, but may be fooled easily by, say, subscripts, non-horizontal text, changes in font, form fields etc.</p>
<p>All those disclaimers aside, it is useful for a quick dump of text from a simple PDF file.</p> <h2>LICENSE</h2>
<p>Same as CAM::PDF</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pkg-&gt;render($pagetree)</dt> 
 
<dt>$pkg-&gt;render($pagetree, $verbose)</dt> 
<dd>Turn a page content tree into a string. This is a class method that should be called like:  <pre>   CAM::PDF::PageText-&gt;render($pagetree);
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>

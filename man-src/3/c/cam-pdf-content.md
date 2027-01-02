---
title: "CAM::PDF::Content(3)"
name: "cam-pdf-content"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-content/"
description: "CAM::PDF::Content – PDF page layout parser"
---

<p>CAM::PDF::Content – PDF page layout parser</p> <h2>LICENSE</h2>
<p>Same as CAM::PDF</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    my $pdf = CAM::PDF-&gt;new($filename);
    
    my $contentTree = $pdf-&gt;getPageContentTree(4);
    $contentTree-&gt;validate() || die 'Syntax error';
    print $contentTree-&gt;render('CAM::PDF::Renderer::Text');
    $pdf-&gt;setPageContent(5, $contentTree-&gt;toString());</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to manipulate the layout commands for a single page of PDF. The page content is passed as a scalar and parsed according to Adobe's PDF Reference 3rd edition (for PDF v1.4). All of the commands from Appendix A of that document are parsed and understood.</p>
<p>Much of the content object's functionality is wrapped up in renderers that can be applied to it. See the canonical renderer, CAM::PDF::GS, and the <b>render()</b> method below for more details.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pkg-&gt;new($content)</dt> 
 
<dt>$pkg-&gt;new($content, $data)</dt> 
 
<dt>$pkg-&gt;new($content, $data, $verbose)</dt> 
<dd>Parse a scalar CONTENT containing PDF page layout content. Returns a parsed, but unvalidated, data structure. <p>The DATA argument is a hash reference of contextual data that may be needed to work with content. This is only needed for <b>toString()</b> method (which needs &quot;doc =&gt; CAM::PDF object&quot; to work with images) and the render methods, to which the DATA reference is passed verbatim. See the individual renderer modules for details about required elements.</p> <p>The VERBOSE boolean indicates whether the parser should Carp when it encounters problems. The default is false.</p> </dd> 
<dt>$self-&gt;parse($contentref)</dt> 
<dd>This is intended to be called by the <b>new()</b> method. The argument should be a reference to the content scalar. It's passed by reference so it is never copied.</dd> 
<dt>$self-&gt;<b>validate()</b></dt> 
<dd>Returns a boolean if the parsed content tree conforms to the PDF specification.</dd> 
<dt>$self-&gt;render($rendererclass)</dt> 
<dd>Traverse the content tree using the specified rendering class. See CAM::PDF::GS or CAM::PDF::Renderer::Text for renderer examples. Renderers should typically derive from CAM::PDF::GS, but it's not essential. Typically returns an instance of the renderer class. <p>The rendering class is loaded via &quot;require&quot; if not already in memory.</p> </dd> 
<dt>$self-&gt;<b>computeGS()</b></dt> 
 
<dt>$self-&gt;computeGS($skiptext)</dt> 
<dd>Traverses the content tree and computes the coordinates of each graphic point along the way. If the $skiptext boolean is true (default: false) then text blocks are ignored to save time, since they do not change the global graphic state. <p>This is a thin wrapper around <b>render()</b> with CAM::PDF::GS or CAM::PDF::GS::NoText selected as the rendering class.</p> </dd> 
<dt>$self-&gt;<b>findImages()</b></dt> 
<dd>Traverse the content tree, accumulating embedded images and image references, according to the CAM::PDF::Renderer::Images renderer.</dd> 
<dt>$self-&gt;traverse($rendererclass)</dt> 
<dd>This recursive method is typically called only by wrapper methods, like <b>render()</b>. It instantiates renderers as needed and calls methods on them.</dd> 
<dt>$self-&gt;<b>toString()</b></dt> 
<dd>Flattens a content tree back into a scalar, ready to be inserted back into a PDF document. Since whitespace is discarded by the parser, the resulting scalar will not be identical to the original.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>

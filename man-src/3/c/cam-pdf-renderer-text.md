---
title: "CAM::PDF::Renderer::Text(3)"
name: "cam-pdf-renderer-text"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-renderer-text/"
description: "CAM::PDF::Renderer::Text – Render an ASCII image of a PDF page"
---

<p>CAM::PDF::Renderer::Text – Render an ASCII image of a PDF page</p> <h2>LICENSE</h2>
<p>See CAM::PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    my $pdf = CAM::PDF-&gt;new($filename);
    my $contentTree = $pdf-&gt;getPageContentTree(4);
    $contentTree-&gt;render("CAM::PDF::Renderer::Text");</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to print to STDOUT the coordinates of each node of a page layout. It is written both for debugging and as a minimal example of a renderer.</p> <h2>GLOBALS</h2>
<p>The $CAM::PDF::Renderer::Text::xdensity and $CAM::PDF::Renderer::Text::ydensity define the scale of the ASCII graphical output device. They both default to 6.0.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pkg-&gt;<b>new()</b></dt> 
<dd>Calls the superclass constructor, and initializes the ASCII PDF page.</dd> 
<dt>$self-&gt;renderText($string)</dt> 
<dd>Prints the characters of the screen to our virtual ASCII framebuffer.</dd> 
<dt>$self-&gt;<b>toString()</b></dt> 
<dd>Serializes the framebuffer into a single string that can be easily printed.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>

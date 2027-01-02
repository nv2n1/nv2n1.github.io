---
title: "CAM::PDF::Renderer::Dump(3)"
name: "cam-pdf-renderer-dump"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-renderer-dump/"
description: "CAM::PDF::Renderer::Dump – Print the graphic state of each node"
---

<p>CAM::PDF::Renderer::Dump – Print the graphic state of each node</p> <h2>LICENSE</h2>
<p>See CAM::PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    my $pdf = CAM::PDF-&gt;new($filename);
    my $contentTree = $pdf-&gt;getPageContentTree(4);
    $contentTree-&gt;render("CAM::PDF::Renderer::Dump");</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to print to STDOUT the coordinates of each node of a page layout. It is written both for debugging and as a minimal example of a renderer.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;renderText($string)</dt> 
<dd>Prints the string prefixed by its device and user coordinates.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>

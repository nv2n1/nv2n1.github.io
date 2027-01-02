---
title: "CAM::PDF::Renderer::Images(3)"
name: "cam-pdf-renderer-images"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-renderer-images/"
description: "CAM::PDF::Renderer::Images – Find all of the images in a page"
---

<p>CAM::PDF::Renderer::Images – Find all of the images in a page</p> <h2>LICENSE</h2>
<p>See CAM::PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>    use CAM::PDF;
    my $pdf = CAM::PDF-&gt;new($filename);
    my $contentTree = $pdf-&gt;getPageContentTree(4);
    my $gs = $contentTree-&gt;findImages();
    my @imageNodes = @{$gs-&gt;{images}};</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to identify all image nodes in a page content tree.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;<b>new()</b></dt> 
<dd>Creates a new renderer.</dd> 
<dt>$self-&gt;<b>clone()</b></dt> 
<dd>Duplicates an instance. The new instance deliberately shares its &quot;images&quot; property with the original instance.</dd> 
<dt>$self-&gt;Do(DATA...)</dt> 
<dd>Record an indirect image node.</dd> 
<dt>$self-&gt;BI(DATA...)</dt> 
<dd>Record an inline image node.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>

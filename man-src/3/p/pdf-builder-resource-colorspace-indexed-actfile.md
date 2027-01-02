---
title: "PDF::Builder::Resource::ColorSpace::Indexed::ACTFile(3)"
name: "pdf-builder-resource-colorspace-indexed-actfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-colorspace-indexed-actfile/"
description: "PDF::Builder::Resource::ColorSpace::Indexed::ACTFile – Adobe Color Table support"
---

<p>PDF::Builder::Resource::ColorSpace::Indexed::ACTFile – Adobe Color Table support</p>
<p>Inherits from PDF::Builder::Resource::ColorSpace::Indexed</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $cs = PDF::Builder::Resource::ColorSpace::Indexed::ACTFile-&gt;new($pdf, $actfile)
</pre>

<p>Returns a new colorspace object created from an Adobe color table file (ACT/8BCT). See Adobe Photoshop(R) 6.0 -- File Formats Specification Version 6.0 Release 2, November 2000 for details.</p>

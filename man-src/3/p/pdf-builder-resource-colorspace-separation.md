---
title: "PDF::Builder::Resource::ColorSpace::Separation(3)"
name: "pdf-builder-resource-colorspace-separation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-colorspace-separation/"
description: "PDF::Builder::Resource::ColorSpace::Separation – Support for color space separations"
---

<p>PDF::Builder::Resource::ColorSpace::Separation – Support for color space separations</p>
<p>Inherits from PDF::Builder::Resource::ColorSpace</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $cs = PDF::Builder::Resource::ColorSpace::Separation-&gt;new($pdf, $key, @colors)
</pre>

<p>Returns a new colorspace object.</p> <h3>color</h3>
<pre>    @color = $res-&gt;color()
</pre>

<p>Returns the base-color of the Separation-Colorspace.</p> <h3>tintname</h3>
<pre>    $tintname = $res-&gt;tintname($tintname)
</pre>

<p>Returns the tint-name of the Separation-Colorspace.</p>

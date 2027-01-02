---
title: "Graphics::Magick(3)"
name: "graphics-magick"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-magick/"
description: "Graphics::Magick – Perl extension for calling GraphicsMagick's libGraphicsMagick routines"
---

<p>Graphics::Magick – Perl extension for calling GraphicsMagick's libGraphicsMagick routines</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Magick;
  p = new Graphics::Magick;
  p-&gt;Read("imagefile");
  p-&gt;Set(attribute =&gt; value, ...)
  ($a, ...) = p-&gt;Get("attribute", ...)
  p-&gt;routine(parameter =&gt; value, ...)
  p-&gt;Mogrify("Routine", parameter =&gt; value, ...)
  p-&gt;Write("filename");</code></pre><h2>DESCRIPTION</h2>
<p>This Perl extension allows the reading, manipulation and writing of a large number of image file formats using the GraphicsMagick library. It was originally developed to be used by CGI scripts for Web pages.</p>
<p>A Web page has been set up for this extension. See:</p>

<pre>  http://www.GraphicsMagick.org/www/perl.html
</pre> <h2>AUTHOR</h2>
<p>Kyle Shorter magick@wizards.dupont.com</p> <h2>BUGS</h2>
<p>Has all the bugs of GraphicsMagick and much, much more!</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>

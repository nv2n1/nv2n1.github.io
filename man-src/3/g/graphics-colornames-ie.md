---
title: "Graphics::ColorNames::IE(3)"
name: "graphics-colornames-ie"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colornames-ie/"
description: "Graphics::ColorNames::IE – MS Internet Explorer color names and equivalent RGB values"
---

<p>Graphics::ColorNames::IE – MS Internet Explorer color names and equivalent RGB values</p> <h2>SYNOPSIS</h2>
<pre><code>  require Graphics::ColorNames::IE;
  $NameTable = Graphics::ColorNames::IE-&gt;NamesRgbTable();
  $RgbBlack  = $NameTable-&gt;{black};</code></pre><h2>DESCRIPTION</h2>
<p>This module defines color names and their associated RGB values recognized by Microsoft Internet Explorer.</p>
<p>This currently is a subset of the colors defined by CSS and SVG specifications.</p>
<p>See the documentation of Graphics::ColorNames for information how to use this module.</p> <h3>NOTE</h3>
<p>Although Microsoft calls them &quot;X11 color names&quot;, some of them are not identical to the definitions in the X Specification.</p> <h2>SEE ALSO</h2>
<p>&quot;Graphics::ColorNames::WWW&quot;, MSDN &lt;http://msdn.microsoft.com/library/en-us/dnwebgen/html/X11_names.asp&gt;</p> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p>
<p>Based on &quot;Graphics::ColorNames::HTML&quot; by Robert Rothenberg.</p> <h2>LICENSE</h2>
<p>Copyright 2005-2009 Claus Färber.</p>
<p>Copyright 2001-2004 Robert Rothenberg.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

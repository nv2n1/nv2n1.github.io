---
title: "Graphics::ColorNames::SVG(3)"
name: "graphics-colornames-svg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colornames-svg/"
description: "Graphics::ColorNames::SVG – SVG color names and equivalent RGB values"
---

<p>Graphics::ColorNames::SVG – SVG color names and equivalent RGB values</p> <h2>SYNOPSIS</h2>
<pre><code>  require Graphics::ColorNames::SVG;
  $NameTable = Graphics::ColorNames::SVG-&gt;NamesRgbTable();
  $RgbBlack  = $NameTable-&gt;{black};</code></pre><h2>DESCRIPTION</h2>
<p>This module defines color names and their associated RGB values from the SVG 1.2 Specification.</p>
<p>It is currently an alias for Graphic::ColorNames::WWW. This may change in the future. It is recommended to use the WWW module, which will always implement a superset of this module.</p>
<p>See the documentation of Graphics::ColorNames for information how to use this module.</p> <h2>SEE ALSO</h2>
<p>Graphics::ColorNames::WWW, Scalable Vector Graphics (SVG) 1.1 Specification, Section 4.2 (&lt;http://www.w3.org/TR/SVG/types.html#ColorKeywords&gt;)</p> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008-2009 Claus Färber.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Graphics::ColorNames::CSS(3)"
name: "graphics-colornames-css"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colornames-css/"
description: "Graphics::ColorNames::CSS – CSS color names and equivalent RGB values"
---

<p>Graphics::ColorNames::CSS – CSS color names and equivalent RGB values</p> <h2>SYNOPSIS</h2>
<pre><code>  require Graphics::ColorNames::CSS;
  $NameTable = Graphics::ColorNames::CSS-&gt;NamesRgbTable();
  $RgbBlack  = $NameTable-&gt;{black};</code></pre><h2>DESCRIPTION</h2>
<p>This module defines color names and their associated RGB values from the CSS Color Module Level 3 W3C Working Draft of 2008-07-21.</p>
<p>It is currently an alias for Graphic::ColorNames::WWW. This may change in the future. It is recommended to use the WWW module, which will always implement a superset of this module.</p>
<p>See the documentation of Graphics::ColorNames for information how to use this module.</p> <h2>SEE ALSO</h2>
<p>Graphics::ColorNames::WWW, CSS Color Module Level 3 (&lt;http://w3.org/TR/CSS3-color&gt;)</p> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2005-2009 Claus Färber.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

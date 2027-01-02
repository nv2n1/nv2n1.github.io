---
title: "Graphics::ColorNames::WWW(3)"
name: "graphics-colornames-www"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-colornames-www/"
description: "Graphics::ColorNames::WWW – WWW color names and equivalent RGB values"
---

<p>Graphics::ColorNames::WWW – WWW color names and equivalent RGB values</p> <h2>SYNOPSIS</h2>
<pre><code>  require Graphics::ColorNames::WWW;
  $NameTable = Graphics::ColorNames::WWW-&gt;NamesRgbTable();
  $RgbBlack  = $NameTable-&gt;{black};</code></pre><h2>DESCRIPTION</h2>
<p>This module defines color names and their associated RGB values from various WWW specifications, such as SVG or CSS as well as common browser implementations.</p>
<p>See the documentation of Graphics::ColorNames for information how to use this module.</p>
<p>Currently, SVG and CSS define the same color keywords and include all color keywords supported by common web browsers. Therefore, the modules Graphics::ColorNames::WWW, Graphics::ColorNames::SVG and Graphics::ColorNames::CSS behave in identical ways.</p>
<p>This may change if the specs should happen to diverge; then this module will become a superset of all color keywords defined by W3C's specs.</p>
<p>It is recommended to use this module unless you require exact compatibility with the CSS and SVG specifications or specific browsers.</p> <h3>NOTE</h3>
<p>Reportedly &quot;fuchsia&quot; was misspelled &quot;fuscia&quot; in an unidentified HTML specification. It also appears to be a common misspelling, so both names are recognized.</p> <h2>LIMITATIONS</h2>
<p>The &quot;transparent&quot; keyword is unsupported. Currently, Graphics::ColorNames does not allow RGBA values.</p>
<p>Further, the system color keywords are not assigned to a fixed RGB value and thus unsupported: &quot;ActiveBorder&quot;, &quot;ActiveCaption&quot;, &quot;AppWorkspace&quot;, &quot;Background&quot;, &quot;ButtonFace&quot;, &quot;ButtonHighlight&quot;, &quot;ButtonShadow&quot;, &quot;ButtonText&quot;, &quot;CaptionText&quot;, &quot;GrayText&quot;, &quot;Highlight&quot;, &quot;HighlightText&quot;, &quot;InactiveBorder&quot;, &quot;InactiveCaption&quot;, &quot;InactiveCaptionText&quot;, &quot;InfoBackground&quot;, &quot;InfoText&quot;, &quot;Menu&quot;, &quot;MenuText&quot;, &quot;Scrollbar&quot;, &quot;ThreeDDarkShadow&quot;, &quot;ThreeDFace&quot;, &quot;ThreeDHighlight&quot;, &quot;ThreeDLightShadow&quot;, &quot;ThreeDShadow&quot;, &quot;Window&quot;, &quot;WindowFrame&quot;, &quot;WindowText&quot; (these are deprecated in CSS3)</p> <h2>SEE ALSO</h2>
<p>Graphics::ColorNames::HTML, Graphics::ColorNames::CSS, Graphics::ColorNames::SVG</p> <h2>AUTHOR</h2>
<p>Claus Färber &lt;CFAERBER@cpan.org&gt;</p>
<p>Based on &quot;Graphics::ColorNames::HTML&quot; by Robert Rothenberg.</p> <h2>LICENSE</h2>
<p>Copyright 2005-2009 Claus Färber.</p>
<p>Copyright 2001-2004 Robert Rothenberg.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

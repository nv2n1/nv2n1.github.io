---
title: "Pango::Font(3)"
name: "pango-font"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-font/"
description: "Pango::Font – a rendering-system independent font representation"
---

<p>Pango::Font – a rendering-system independent font representation</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::Font
</pre> <h2>METHODS</h2> <h3>fontdescription = $font-&gt;<b>describe</b></h3> <h3>fontdescription = $font-&gt;<b>describe_with_absolute_size</b></h3>
<p>Since: pango 1.14</p> <h3>list = Pango::extents_to_pixels ($inclusive, $nearest)</h3>
<ul> <li>$inclusive (array reference)</li> <li>$nearest (array reference)</li>
</ul>
<p>Since: pango 1.16</p> <h3>fontmap = $font-&gt;<b>get_font_map</b></h3>
<p>Since: pango 1.10</p> <h3>list = $font-&gt;<b>get_glyph_extents</b> ($glyph)</h3>
<dl> 
<dt>•</dt> 
<dd>$glyph (integer)</dd>
</dl> <h3>fontmetrics = $font-&gt;<b>get_metrics</b> ($language)</h3>
<dl> 
<dt>•</dt> 
<dd>$language (Pango::Language)</dd>
</dl> <h3>integer = Pango::units_from_double ($d)</h3>
<dl> 
<dt>•</dt> 
<dd>$d (double)</dd>
</dl>
<p>Since: pango 1.16</p> <h3>double = Pango::units_to_double ($i)</h3>
<dl> 
<dt>•</dt> 
<dd>$i (integer)</dd>
</dl>
<p>Since: pango 1.16</p> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

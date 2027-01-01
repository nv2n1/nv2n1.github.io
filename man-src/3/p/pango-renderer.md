---
title: "Pango::Renderer(3)"
name: "pango-renderer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-renderer/"
description: "Pango::Renderer – a base class for pango rendering"
---

<p>Pango::Renderer – a base class for pango rendering</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::Renderer
</pre> <h2>METHODS</h2> <h3>$renderer-&gt;<b>activate</b></h3>
<p>Since: pango 1.8</p> <h3>color or undef = $renderer-&gt;<b>get_color</b> ($part)</h3>
<dl> 
<dt>•</dt> 
<dd>$part (Pango::RenderPart)</dd>
</dl>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>set_color</b> ($part, $color)</h3>
<ul> <li>$part (Pango::RenderPart)</li> <li>$color (Pango::Color or undef)</li>
</ul>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>deactivate</b></h3>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>draw_error_underline</b> ($x, $y, $width, $height)</h3>
<ul> <li>$x (integer)</li> <li>$y (integer)</li> <li>$width (integer)</li> <li>$height (integer)</li>
</ul>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>draw_glyph</b> ($font, $glyph, $x, $y)</h3>
<ul> <li>$font (Pango::Font)</li> <li>$glyph (integer)</li> <li>$x (double)</li> <li>$y (double)</li>
</ul>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>draw_layout</b> ($layout, $x, $y)</h3>
<ul> <li>$layout (Pango::Layout)</li> <li>$x (integer)</li> <li>$y (integer)</li>
</ul>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>draw_layout_line</b> ($line, $x, $y)</h3>
<ul> <li>$line (Pango::LayoutLine)</li> <li>$x (integer)</li> <li>$y (integer)</li>
</ul>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>draw_rectangle</b> ($part, $x, $y, $width, $height)</h3>
<ul> <li>$part (Pango::RenderPart)</li> <li>$x (integer)</li> <li>$y (integer)</li> <li>$width (integer)</li> <li>$height (integer)</li>
</ul>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>draw_trapezoid</b> ($part, $y1_, $x11, $x21, $y2, $x12, $x22)</h3>
<ul> <li>$part (Pango::RenderPart)</li> <li>$y1_ (double)</li> <li>$x11 (double)</li> <li>$x21 (double)</li> <li>$y2 (double)</li> <li>$x12 (double)</li> <li>$x22 (double)</li>
</ul>
<p>Since: pango 1.8</p> <h3>layout = $renderer-&gt;<b>get_layout</b></h3>
<p>Since: pango 1.20</p> <h3>layoutline = $renderer-&gt;<b>get_layout_line</b></h3>
<p>Since: pango 1.20</p> <h3>matrix or undef = $renderer-&gt;<b>get_matrix</b></h3>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>set_matrix</b> ($matrix)</h3>
<dl> 
<dt>•</dt> 
<dd>$matrix (Pango::Matrix or undef)</dd>
</dl>
<p>Since: pango 1.8</p> <h3>$renderer-&gt;<b>part_changed</b> ($part)</h3>
<dl> 
<dt>•</dt> 
<dd>$part (Pango::RenderPart)</dd>
</dl>
<p>Since: pango 1.8</p> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::RenderPart</h3>
<ul> <li>'foreground' / 'PANGO_RENDER_PART_FOREGROUND'</li> <li>'background' / 'PANGO_RENDER_PART_BACKGROUND'</li> <li>'underline' / 'PANGO_RENDER_PART_UNDERLINE'</li> <li>'strikethrough' / 'PANGO_RENDER_PART_STRIKETHROUGH'</li> <li>'overline' / 'PANGO_RENDER_PART_OVERLINE'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

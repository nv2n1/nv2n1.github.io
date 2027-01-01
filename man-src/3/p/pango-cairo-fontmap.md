---
title: "Pango::Cairo::FontMap(3)"
name: "pango-cairo-fontmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-cairo-fontmap/"
description: "Pango::Cairo::FontMap – Pango font maps with Cairo"
---

<p>Pango::Cairo::FontMap – Pango font maps with Cairo</p> <h2>HIERARCHY</h2>
<pre>  Glib::Interface
  +----Pango::Cairo::FontMap
</pre> <h2>METHODS</h2> <h3>fontmap = Pango::Cairo::FontMap-&gt;<b>new</b></h3> <h3>fontmap = Pango::Cairo::FontMap-&gt;<b>new_for_font_type</b> ($fonttype)</h3>
<dl> 
<dt>•</dt> 
<dd>$fonttype (Cairo::FontType)</dd>
</dl>
<p>Since: pango 1.18</p> <h3>scalar = $fontmap-&gt;<b>create_context</b></h3> <h3>fontmap = Pango::Cairo::FontMap-&gt;<b>get_default</b></h3> <h3>fonttype = $fontmap-&gt;<b>get_font_type</b></h3>
<p>Since: pango 1.18</p> <h3>double = $fontmap-&gt;<b>get_resolution</b></h3> <h3>$fontmap-&gt;<b>set_resolution</b> ($dpi)</h3>
<dl> 
<dt>•</dt> 
<dd>$dpi (double)</dd>
</dl> <h2>SEE ALSO</h2>
<p>Pango, Glib::Interface</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

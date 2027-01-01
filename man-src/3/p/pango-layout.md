---
title: "Pango::Layout(3)"
name: "pango-layout"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-layout/"
description: "Pango::Layout – an object representing a paragraph of text with attributes"
---

<p>Pango::Layout – an object representing a paragraph of text with attributes</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::Layout
</pre> <h2>METHODS</h2> <h3>layout = Pango::Layout-&gt;<b>new</b> ($context)</h3>
<dl> 
<dt>•</dt> 
<dd>$context (Pango::Context)</dd>
</dl> <h3>alignment = $layout-&gt;<b>get_alignment</b></h3> <h3>$layout-&gt;<b>set_alignment</b> ($alignment)</h3>
<dl> 
<dt>•</dt> 
<dd>$alignment (Pango::Alignment)</dd>
</dl> <h3>attrlist or undef = $layout-&gt;<b>get_attributes</b></h3> <h3>$layout-&gt;<b>set_attributes</b> ($attrs)</h3>
<dl> 
<dt>•</dt> 
<dd>$attrs (Pango::AttrList or undef)</dd>
</dl> <h3>boolean = $layout-&gt;<b>get_auto_dir</b></h3>
<p>Since: pango 1.4</p> <h3>$layout-&gt;<b>set_auto_dir</b> ($auto_dir)</h3>
<dl> 
<dt>•</dt> 
<dd>$auto_dir (boolean)</dd>
</dl>
<p>Since: pango 1.4</p> <h3>integer = $layout-&gt;<b>get_baseline</b></h3>
<p>Since: pango 1.22</p> <h3>$layout-&gt;<b>context_changed</b></h3> <h3>context = $layout-&gt;<b>get_context</b></h3> <h3>layout = $src-&gt;<b>copy</b></h3> <h3>(strong_pos, weak_pos) = $layout-&gt;<b>get_cursor_pos</b> ($index)</h3>
<dl> 
<dt>•</dt> 
<dd>$index_ (integer)</dd>
</dl> <h3>ellipsizemode = $layout-&gt;<b>get_ellipsize</b></h3>
<p>Since: pango 1.6</p> <h3>$layout-&gt;<b>set_ellipsize</b> ($ellipsize)</h3>
<dl> 
<dt>•</dt> 
<dd>$ellipsize (Pango::EllipsizeMode)</dd>
</dl>
<p>Since: pango 1.6</p> <h3>(ink_rect, logical_rect) = $layout-&gt;<b>get_extents</b></h3> <h3>(ink_rect, logical_rect) = $layout-&gt;<b>get_pixel_extents</b></h3> <h3>fontdescription or undef = $layout-&gt;<b>get_font_description</b></h3>
<p>Since: pango 1.8</p> <h3>$layout-&gt;<b>set_font_description</b> ($desc)</h3>
<dl> 
<dt>•</dt> 
<dd>$desc (Pango::FontDescription or undef)</dd>
</dl> <h3>integer = $layout-&gt;<b>get_height</b></h3>
<p>Since: pango 1.20</p> <h3>$layout-&gt;<b>set_height</b> ($height)</h3>
<dl> 
<dt>•</dt> 
<dd>$height (integer)</dd>
</dl>
<p>Since: pango 1.20</p> <h3>integer = $layout-&gt;<b>get_indent</b></h3> <h3>$layout-&gt;<b>set_indent</b> ($newval)</h3>
<dl> 
<dt>•</dt> 
<dd>$newval (integer)</dd>
</dl> <h3>array reference = $layout-&gt;<b>index_to_pos</b> ($index_)</h3>
<dl> 
<dt>•</dt> 
<dd>$index_ (integer)</dd>
</dl> <h3>boolean = $layout-&gt;<b>is_ellipsized</b></h3>
<p>Since: pango 1.16</p> <h3>boolean = $layout-&gt;<b>is_wrapped</b></h3>
<p>Since: pango 1.16</p> <h3>layoutiter = $layout-&gt;<b>get_iter</b></h3> <h3>integer = $layout-&gt;<b>get_justify</b></h3> <h3>$layout-&gt;<b>set_justify</b> ($newval)</h3>
<dl> 
<dt>•</dt> 
<dd>$newval (integer)</dd>
</dl> <h3>integer = $layout-&gt;<b>get_line_count</b></h3> <h3>layoutline or undef = $layout-&gt;<b>get_line</b> ($line)</h3>
<dl> 
<dt>•</dt> 
<dd>$line (integer)</dd>
</dl> <h3>layoutline or undef = $layout-&gt;<b>get_line_readonly</b> ($line)</h3>
<dl> 
<dt>•</dt> 
<dd>$line (integer)</dd>
</dl>
<p>Since: pango 1.16</p> <h3>list = $layout-&gt;<b>get_lines</b></h3> <h3>list = $layout-&gt;<b>get_lines_readonly</b></h3>
<p>Since: pango 1.16</p> <h3>list = $layout-&gt;<b>get_log_attrs</b></h3>
<p>Returns a list of Pango::LogAttr's</p> <h3>$layout-&gt;<b>set_markup</b> ($markup)</h3>
<dl> 
<dt>•</dt> 
<dd>$markup (string)</dd>
</dl> <h3>accel_char = $layout-&gt;<b>set_markup_with_accel</b> ($markup, $accel_marker)</h3>
<ul> <li>$markup (string)</li> <li>$accel_marker (character)</li>
</ul> <h3>(new_index, new_trailing) = $layout-&gt;<b>move_cursor_visually</b> ($strong, $old_index, $old_trailing, $direction)</h3>
<ul> <li>$strong (boolean)</li> <li>$old_index (integer)</li> <li>$old_trailing (integer)</li> <li>$direction (integer)</li>
</ul> <h3>list = $layout-&gt;<b>get_pixel_extents</b></h3> <h3>(width, height) = $layout-&gt;<b>get_pixel_size</b></h3> <h3>integer = $layout-&gt;<b>get_single_paragraph_mode</b></h3> <h3>$layout-&gt;<b>set_single_paragraph_mode</b> ($newval)</h3>
<dl> 
<dt>•</dt> 
<dd>$newval (integer)</dd>
</dl> <h3>(width, height) = $layout-&gt;<b>get_size</b></h3> <h3>integer = $layout-&gt;<b>get_spacing</b></h3> <h3>$layout-&gt;<b>set_spacing</b> ($newval)</h3>
<dl> 
<dt>•</dt> 
<dd>$newval (integer)</dd>
</dl> <h3>tabarray or undef = $layout-&gt;<b>get_tabs</b></h3> <h3>$layout-&gt;<b>set_tabs</b> ($tabs)</h3>
<dl> 
<dt>•</dt> 
<dd>$tabs (Pango::TabArray or undef)</dd>
</dl> <h3>string = $layout-&gt;<b>get_text</b></h3> <h3>$layout-&gt;<b>set_text</b> ($text)</h3>
<dl> 
<dt>•</dt> 
<dd>$text (string)</dd>
</dl> <h3>integer = $layout-&gt;<b>get_unknown_glyphs_count</b></h3>
<p>Since: pango 1.16</p> <h3>integer = $layout-&gt;<b>get_width</b></h3> <h3>$layout-&gt;<b>set_width</b> ($newval)</h3>
<dl> 
<dt>•</dt> 
<dd>$newval (integer)</dd>
</dl> <h3>wrapmode = $layout-&gt;<b>get_wrap</b></h3> <h3>$layout-&gt;<b>set_wrap</b> ($wrap)</h3>
<dl> 
<dt>•</dt> 
<dd>$wrap (Pango::WrapMode)</dd>
</dl> <h3>(index, trailing) = $layout-&gt;<b>xy_to_index</b> ($x, $y)</h3>
<ul> <li>$x (integer)</li> <li>$y (integer)</li>
</ul> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Alignment</h3>
<ul> <li>'left' / 'PANGO_ALIGN_LEFT'</li> <li>'center' / 'PANGO_ALIGN_CENTER'</li> <li>'right' / 'PANGO_ALIGN_RIGHT'</li>
</ul> <h3>enum Pango::EllipsizeMode</h3>
<ul> <li>'none' / 'PANGO_ELLIPSIZE_NONE'</li> <li>'start' / 'PANGO_ELLIPSIZE_START'</li> <li>'middle' / 'PANGO_ELLIPSIZE_MIDDLE'</li> <li>'end' / 'PANGO_ELLIPSIZE_END'</li>
</ul> <h3>enum Pango::WrapMode</h3>
<ul> <li>'word' / 'PANGO_WRAP_WORD'</li> <li>'char' / 'PANGO_WRAP_CHAR'</li> <li>'word-char' / 'PANGO_WRAP_WORD_CHAR'</li> <li>'none' / 'PANGO_WRAP_NONE'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

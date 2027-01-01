---
title: "Pango::FontDescription(3)"
name: "pango-fontdescription"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-fontdescription/"
description: "Pango::FontDescription – Pango object to represent a description of a font"
---

<p>Pango::FontDescription – Pango object to represent a description of a font</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::FontDescription
</pre> <h2>METHODS</h2> <h3>fontdescription = Pango::FontDescription-&gt;<b>new</b></h3> <h3>$desc-&gt;<b>set_absolute_size</b> ($size)</h3>
<dl> 
<dt>•</dt> 
<dd>$size (double)</dd>
</dl>
<p>Since: pango 1.8</p> <h3>boolean = $desc-&gt;<b>better_match</b> ($old_match, $new_match)</h3>
<ul> <li>$old_match (Pango::FontDescription or undef)</li> <li>$new_match (Pango::FontDescription)</li>
</ul> <h3>boolean = $desc1-&gt;<b>equal</b> ($desc2)</h3>
<dl> 
<dt>•</dt> 
<dd>$desc2 (Pango::FontDescription)</dd>
</dl> <h3>string = $desc-&gt;<b>get_family</b></h3> <h3>$desc-&gt;<b>set_family</b> ($family)</h3>
<dl> 
<dt>•</dt> 
<dd>$family (string)</dd>
</dl> <h3>$desc-&gt;<b>set_family_static</b> ($family)</h3>
<dl> 
<dt>•</dt> 
<dd>$family (string)</dd>
</dl> <h3>fontdescription = Pango::FontDescription-&gt;<b>from_string</b> ($str)</h3>
<dl> 
<dt>•</dt> 
<dd>$str (string)</dd>
</dl> <h3>gravity = $desc-&gt;<b>get_gravity</b></h3>
<p>Since: pango 1.16</p> <h3>$desc-&gt;<b>set_gravity</b> ($gravity)</h3>
<dl> 
<dt>•</dt> 
<dd>$gravity (Pango::Gravity)</dd>
</dl>
<p>Since: pango 1.16</p> <h3>integer = $desc-&gt;<b>hash</b></h3> <h3>$desc-&gt;<b>merge</b> ($desc_to_merge, $replace_existing)</h3>
<ul> <li>$desc_to_merge (Pango::FontDescription)</li> <li>$replace_existing (boolean)</li>
</ul> <h3>$desc-&gt;<b>merge_static</b> ($desc_to_merge, $replace_existing)</h3>
<ul> <li>$desc_to_merge (Pango::FontDescription)</li> <li>$replace_existing (boolean)</li>
</ul> <h3>fontmask = $desc-&gt;<b>get_set_fields</b></h3> <h3>integer = $desc-&gt;<b>get_size</b></h3> <h3>boolean = $desc-&gt;<b>get_size_is_absolute</b></h3>
<p>Since: pango 1.8</p> <h3>$desc-&gt;<b>set_size</b> ($size)</h3>
<dl> 
<dt>•</dt> 
<dd>$size (integer)</dd>
</dl> <h3>stretch = $desc-&gt;<b>get_stretch</b></h3> <h3>$desc-&gt;<b>set_stretch</b> ($stretch)</h3>
<dl> 
<dt>•</dt> 
<dd>$stretch (Pango::Stretch)</dd>
</dl> <h3>style = $desc-&gt;<b>get_style</b></h3> <h3>$desc-&gt;<b>set_style</b> ($style)</h3>
<dl> 
<dt>•</dt> 
<dd>$style (Pango::Style)</dd>
</dl> <h3>string = $desc-&gt;<b>to_filename</b></h3> <h3>string = $desc-&gt;<b>to_string</b></h3> <h3>$desc-&gt;<b>unset_fields</b> ($to_unset)</h3>
<dl> 
<dt>•</dt> 
<dd>$to_unset (Pango::FontMask)</dd>
</dl> <h3>variant = $desc-&gt;<b>get_variant</b></h3> <h3>$desc-&gt;<b>set_variant</b> ($variant)</h3>
<dl> 
<dt>•</dt> 
<dd>$variant (Pango::Variant)</dd>
</dl> <h3>weight = $desc-&gt;<b>get_weight</b></h3> <h3>$desc-&gt;<b>set_weight</b> ($weight)</h3>
<dl> 
<dt>•</dt> 
<dd>$weight (Pango::Weight)</dd>
</dl> <h2>ENUMS AND FLAGS</h2> <h3>flags Pango::FontMask</h3>
<ul> <li>'family' / 'PANGO_FONT_MASK_FAMILY'</li> <li>'style' / 'PANGO_FONT_MASK_STYLE'</li> <li>'variant' / 'PANGO_FONT_MASK_VARIANT'</li> <li>'weight' / 'PANGO_FONT_MASK_WEIGHT'</li> <li>'width' / 'PANGO_FONT_MASK_WIDTH'</li> <li>'stretch' / 'PANGO_FONT_MASK_STRETCH'</li> <li>'size' / 'PANGO_FONT_MASK_SIZE'</li> <li>'gravity' / 'PANGO_FONT_MASK_GRAVITY'</li> <li>'variations' / 'PANGO_FONT_MASK_VARIATIONS'</li> <li>'features' / 'PANGO_FONT_MASK_FEATURES'</li> <li>'color' / 'PANGO_FONT_MASK_COLOR'</li>
</ul> <h3>enum Pango::Gravity</h3>
<ul> <li>'south' / 'PANGO_GRAVITY_SOUTH'</li> <li>'east' / 'PANGO_GRAVITY_EAST'</li> <li>'north' / 'PANGO_GRAVITY_NORTH'</li> <li>'west' / 'PANGO_GRAVITY_WEST'</li> <li>'auto' / 'PANGO_GRAVITY_AUTO'</li>
</ul> <h3>enum Pango::Stretch</h3>
<ul> <li>'ultra-condensed' / 'PANGO_STRETCH_ULTRA_CONDENSED'</li> <li>'extra-condensed' / 'PANGO_STRETCH_EXTRA_CONDENSED'</li> <li>'condensed' / 'PANGO_STRETCH_CONDENSED'</li> <li>'semi-condensed' / 'PANGO_STRETCH_SEMI_CONDENSED'</li> <li>'normal' / 'PANGO_STRETCH_NORMAL'</li> <li>'semi-expanded' / 'PANGO_STRETCH_SEMI_EXPANDED'</li> <li>'expanded' / 'PANGO_STRETCH_EXPANDED'</li> <li>'extra-expanded' / 'PANGO_STRETCH_EXTRA_EXPANDED'</li> <li>'ultra-expanded' / 'PANGO_STRETCH_ULTRA_EXPANDED'</li>
</ul> <h3>enum Pango::Style</h3>
<ul> <li>'normal' / 'PANGO_STYLE_NORMAL'</li> <li>'oblique' / 'PANGO_STYLE_OBLIQUE'</li> <li>'italic' / 'PANGO_STYLE_ITALIC'</li>
</ul> <h3>enum Pango::Variant</h3>
<ul> <li>'normal' / 'PANGO_VARIANT_NORMAL'</li> <li>'small-caps' / 'PANGO_VARIANT_SMALL_CAPS'</li> <li>'all-small-caps' / 'PANGO_VARIANT_ALL_SMALL_CAPS'</li> <li>'petite-caps' / 'PANGO_VARIANT_PETITE_CAPS'</li> <li>'all-petite-caps' / 'PANGO_VARIANT_ALL_PETITE_CAPS'</li> <li>'unicase' / 'PANGO_VARIANT_UNICASE'</li> <li>'title-caps' / 'PANGO_VARIANT_TITLE_CAPS'</li>
</ul> <h3>enum Pango::Weight</h3>
<ul> <li>'thin' / 'PANGO_WEIGHT_THIN'</li> <li>'ultralight' / 'PANGO_WEIGHT_ULTRALIGHT'</li> <li>'light' / 'PANGO_WEIGHT_LIGHT'</li> <li>'semilight' / 'PANGO_WEIGHT_SEMILIGHT'</li> <li>'book' / 'PANGO_WEIGHT_BOOK'</li> <li>'normal' / 'PANGO_WEIGHT_NORMAL'</li> <li>'medium' / 'PANGO_WEIGHT_MEDIUM'</li> <li>'semibold' / 'PANGO_WEIGHT_SEMIBOLD'</li> <li>'bold' / 'PANGO_WEIGHT_BOLD'</li> <li>'ultrabold' / 'PANGO_WEIGHT_ULTRABOLD'</li> <li>'heavy' / 'PANGO_WEIGHT_HEAVY'</li> <li>'ultraheavy' / 'PANGO_WEIGHT_ULTRAHEAVY'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

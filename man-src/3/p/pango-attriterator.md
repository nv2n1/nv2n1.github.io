---
title: "Pango::AttrIterator(3)"
name: "pango-attriterator"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-attriterator/"
description: "Pango::AttrIterator – used to represent iterators through Pango::AttrLists"
---

<p>Pango::AttrIterator – used to represent iterators through Pango::AttrLists</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::AttrIterator
</pre> <h2>METHODS</h2> <h3>list = $iterator-&gt;<b>get_attrs</b></h3>
<p>Since: pango 1.2</p> <h3>($desc, $lang, $extra_attrs) = $iterator-&gt;<b>get_font</b></h3> <h3>attribute or undef = $iterator-&gt;<b>get</b> ($type)</h3>
<dl> 
<dt>•</dt> 
<dd>$type (Pango::AttrType)</dd>
</dl> <h3>boolean = $iterator-&gt;<b>next</b></h3> <h3>(start, end) = $iterator-&gt;<b>range</b></h3> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::AttrType</h3>
<ul> <li>'invalid' / 'PANGO_ATTR_INVALID'</li> <li>'language' / 'PANGO_ATTR_LANGUAGE'</li> <li>'family' / 'PANGO_ATTR_FAMILY'</li> <li>'style' / 'PANGO_ATTR_STYLE'</li> <li>'weight' / 'PANGO_ATTR_WEIGHT'</li> <li>'variant' / 'PANGO_ATTR_VARIANT'</li> <li>'stretch' / 'PANGO_ATTR_STRETCH'</li> <li>'size' / 'PANGO_ATTR_SIZE'</li> <li>'font-desc' / 'PANGO_ATTR_FONT_DESC'</li> <li>'foreground' / 'PANGO_ATTR_FOREGROUND'</li> <li>'background' / 'PANGO_ATTR_BACKGROUND'</li> <li>'underline' / 'PANGO_ATTR_UNDERLINE'</li> <li>'strikethrough' / 'PANGO_ATTR_STRIKETHROUGH'</li> <li>'rise' / 'PANGO_ATTR_RISE'</li> <li>'shape' / 'PANGO_ATTR_SHAPE'</li> <li>'scale' / 'PANGO_ATTR_SCALE'</li> <li>'fallback' / 'PANGO_ATTR_FALLBACK'</li> <li>'letter-spacing' / 'PANGO_ATTR_LETTER_SPACING'</li> <li>'underline-color' / 'PANGO_ATTR_UNDERLINE_COLOR'</li> <li>'strikethrough-color' / 'PANGO_ATTR_STRIKETHROUGH_COLOR'</li> <li>'absolute-size' / 'PANGO_ATTR_ABSOLUTE_SIZE'</li> <li>'gravity' / 'PANGO_ATTR_GRAVITY'</li> <li>'gravity-hint' / 'PANGO_ATTR_GRAVITY_HINT'</li> <li>'font-features' / 'PANGO_ATTR_FONT_FEATURES'</li> <li>'foreground-alpha' / 'PANGO_ATTR_FOREGROUND_ALPHA'</li> <li>'background-alpha' / 'PANGO_ATTR_BACKGROUND_ALPHA'</li> <li>'allow-breaks' / 'PANGO_ATTR_ALLOW_BREAKS'</li> <li>'show' / 'PANGO_ATTR_SHOW'</li> <li>'insert-hyphens' / 'PANGO_ATTR_INSERT_HYPHENS'</li> <li>'overline' / 'PANGO_ATTR_OVERLINE'</li> <li>'overline-color' / 'PANGO_ATTR_OVERLINE_COLOR'</li> <li>'line-height' / 'PANGO_ATTR_LINE_HEIGHT'</li> <li>'absolute-line-height' / 'PANGO_ATTR_ABSOLUTE_LINE_HEIGHT'</li> <li>'text-transform' / 'PANGO_ATTR_TEXT_TRANSFORM'</li> <li>'word' / 'PANGO_ATTR_WORD'</li> <li>'sentence' / 'PANGO_ATTR_SENTENCE'</li> <li>'baseline-shift' / 'PANGO_ATTR_BASELINE_SHIFT'</li> <li>'font-scale' / 'PANGO_ATTR_FONT_SCALE'</li> <li>'width' / 'PANGO_ATTR_WIDTH'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

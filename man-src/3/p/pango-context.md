---
title: "Pango::Context(3)"
name: "pango-context"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-context/"
description: "Pango::Context – Pango object that stores global information used to control the itemization process"
---

<p>Pango::Context – Pango object that stores global information used to control the itemization process</p> <h2>HIERARCHY</h2>
<pre>  Glib::Object
  +----Pango::Context
</pre> <h2>METHODS</h2> <h3>direction = $context-&gt;<b>get_base_dir</b></h3> <h3>$context-&gt;<b>set_base_dir</b> ($direction)</h3>
<dl> 
<dt>•</dt> 
<dd>$direction (Pango::Direction)</dd>
</dl> <h3>gravity = $context-&gt;<b>get_base_gravity</b></h3>
<p>Since: pango 1.16</p> <h3>$context-&gt;<b>set_base_gravity</b> ($gravity)</h3>
<dl> 
<dt>•</dt> 
<dd>$gravity (Pango::Gravity)</dd>
</dl>
<p>Since: pango 1.16</p> <h3>fontdescription = $context-&gt;<b>get_font_description</b></h3> <h3>$context-&gt;<b>set_font_description</b> ($desc)</h3>
<dl> 
<dt>•</dt> 
<dd>$desc (Pango::FontDescription)</dd>
</dl> <h3>fontmap = $context-&gt;<b>get_font_map</b></h3>
<p>Since: pango 1.6</p> <h3>gravity = $context-&gt;<b>get_gravity</b></h3>
<p>Since: pango 1.16</p> <h3>gravityhint = $context-&gt;<b>get_gravity_hint</b></h3>
<p>Since: pango 1.16</p> <h3>$context-&gt;<b>set_gravity_hint</b> ($hint)</h3>
<dl> 
<dt>•</dt> 
<dd>$hint (Pango::GravityHint)</dd>
</dl>
<p>Since: pango 1.16</p> <h3>language = $context-&gt;<b>get_language</b></h3> <h3>$context-&gt;<b>set_language</b> ($language)</h3>
<dl> 
<dt>•</dt> 
<dd>$language (Pango::Language)</dd>
</dl> <h3>@families = $context-&gt;<b>list_families</b></h3> <h3>font = $context-&gt;<b>load_font</b> ($desc)</h3>
<dl> 
<dt>•</dt> 
<dd>$desc (Pango::FontDescription or undef)</dd>
</dl> <h3>fontset = $context-&gt;<b>load_fontset</b> ($desc, $language)</h3>
<ul> <li>$desc (Pango::FontDescription)</li> <li>$language (Pango::Language or undef)</li>
</ul> <h3>matrix or undef = $context-&gt;<b>get_matrix</b></h3>
<p>Since: pango 1.6</p> <h3>$context-&gt;<b>set_matrix</b> ($matrix)</h3>
<dl> 
<dt>•</dt> 
<dd>$matrix (Pango::Matrix or undef)</dd>
</dl>
<p>Since: pango 1.6</p> <h3>fontmetrics = $context-&gt;<b>get_metrics</b> ($desc, $language)</h3>
<ul> <li>$desc (Pango::FontDescription)</li> <li>$language (Pango::Language or undef)</li>
</ul> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::Direction</h3>
<ul> <li>'ltr' / 'PANGO_DIRECTION_LTR'</li> <li>'rtl' / 'PANGO_DIRECTION_RTL'</li> <li>'ttb-ltr' / 'PANGO_DIRECTION_TTB_LTR'</li> <li>'ttb-rtl' / 'PANGO_DIRECTION_TTB_RTL'</li> <li>'weak-ltr' / 'PANGO_DIRECTION_WEAK_LTR'</li> <li>'weak-rtl' / 'PANGO_DIRECTION_WEAK_RTL'</li> <li>'neutral' / 'PANGO_DIRECTION_NEUTRAL'</li>
</ul> <h3>enum Pango::Gravity</h3>
<ul> <li>'south' / 'PANGO_GRAVITY_SOUTH'</li> <li>'east' / 'PANGO_GRAVITY_EAST'</li> <li>'north' / 'PANGO_GRAVITY_NORTH'</li> <li>'west' / 'PANGO_GRAVITY_WEST'</li> <li>'auto' / 'PANGO_GRAVITY_AUTO'</li>
</ul> <h3>enum Pango::GravityHint</h3>
<ul> <li>'natural' / 'PANGO_GRAVITY_HINT_NATURAL'</li> <li>'strong' / 'PANGO_GRAVITY_HINT_STRONG'</li> <li>'line' / 'PANGO_GRAVITY_HINT_LINE'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Object</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

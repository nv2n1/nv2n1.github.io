---
title: "Pango::TabArray(3)"
name: "pango-tabarray"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pango-tabarray/"
description: "Pango::TabArray – an object containing an array of tab stops"
---

<p>Pango::TabArray – an object containing an array of tab stops</p> <h2>HIERARCHY</h2>
<pre>  Glib::Boxed
  +----Pango::TabArray
</pre> <h2>METHODS</h2> <h3>tabarray = Pango::TabArray-&gt;<b>new</b> ($initial_size, $positions_in_pixels, ...)</h3>
<ul> <li>$initial_size (integer)</li> <li>$positions_in_pixels (boolean)</li> <li>... (list) pairs of Pango::TabAlign's and integers, the alignments and positions of the tab stops.</li>
</ul> <h3>tabarray = Pango::TabArray-&gt;<b>new_with_positions</b> ($initial_size, $positions_in_pixels, ...)</h3>
<ul> <li>$initial_size (integer)</li> <li>$positions_in_pixels (boolean)</li> <li>... (list) pairs of Pango::TabAlign's and integers, the alignments and positions of the tab stops.</li>
</ul>
<p>Alias for new.</p> <h3>boolean = $tab_array-&gt;<b>get_positions_in_pixels</b></h3> <h3>$tab_array-&gt;<b>resize</b> ($new_size)</h3>
<dl> 
<dt>•</dt> 
<dd>$new_size (integer)</dd>
</dl> <h3>integer = $tab_array-&gt;<b>get_size</b></h3> <h3>list = $tab_array-&gt;<b>get_tab</b> ($tab_index)</h3>
<dl> 
<dt>•</dt> 
<dd>$tab_index (integer)</dd>
</dl> <h3>$tab_array-&gt;<b>set_tab</b> ($tab_index, $alignment, $location)</h3>
<ul> <li>$tab_index (integer)</li> <li>$alignment (Pango::TabAlign)</li> <li>$location (integer)</li>
</ul> <h3>list = $tab_array-&gt;<b>get_tabs</b></h3>
<p>Returns a list of Pango::TabAlign's, alignments, and integers, locations. Even elemtents are alignments and odd elements are locations, so 0 is the first alignment and 1 is the first location, 2 the second alignment, 3 the second location, etc.</p> <h2>ENUMS AND FLAGS</h2> <h3>enum Pango::TabAlign</h3>
<ul> <li>'left' / 'PANGO_TAB_LEFT'</li> <li>'right' / 'PANGO_TAB_RIGHT'</li> <li>'center' / 'PANGO_TAB_CENTER'</li> <li>'decimal' / 'PANGO_TAB_DECIMAL'</li>
</ul> <h2>SEE ALSO</h2>
<p>Pango, Glib::Boxed</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Pango for a full notice.</p>

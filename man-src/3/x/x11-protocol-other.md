---
title: "X11::Protocol::Other(3)"
name: "x11-protocol-other"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-protocol-other/"
description: "X11::Protocol::Other – miscellaneous X11::Protocol helpers"
---

<p>X11::Protocol::Other -- miscellaneous X11::Protocol helpers</p> <h2>SYNOPSIS</h2>
<pre><code> use X11::Protocol::Other;</code></pre><h2>DESCRIPTION</h2>
<p>This is some helper functions for &quot;X11::Protocol&quot;.</p> <h2>EXPORTS</h2>
<p>Nothing is exported by default, but the functions can be requested in usual &quot;Exporter&quot; style,</p>

<pre>    use X11::Protocol::Other 'visual_is_dynamic';
    if (visual_is_dynamic ($X, $visual_id)) {
      ...
    }
</pre>
<p>Or just called with full package name</p>

<pre>    use X11::Protocol::Other;
    if (X11::Protocol::Other::visual_is_dynamic ($X, $visual_id)) {
      ...
    }
</pre>
<p>There's no &quot;:all&quot; tag since this module is meant as a grab-bag of functions and to import as-yet unknown things would be asking for name clashes.</p> <h2>FUNCTIONS</h2> <h3>Screen Finding</h3>
<dl> 
<dt>&quot;$number = root_to_screen ($X, $root)&quot;</dt> 
 
<dt>&quot;$hashref = root_to_screen_info ($X, $root)&quot;</dt> 
<dd>Return the screen number or screen info hash for a given root window. $root can be any XID integer on $X. If it's not one of the root windows then the return is &quot;undef&quot;.</dd> 
<dt>&quot;$number = default_colormap_to_screen ($X, $colormap)&quot;</dt> 
 
<dt>&quot;$hashref = default_colormap_to_screen_info ($X, $colormap)&quot;</dt> 
<dd>Return the screen number or screen info hash for a given default colormap. $colormap can be any XID integer on $X. If it's not one of the screen default colormaps then the return is &quot;undef&quot;.</dd>
</dl> <h3>Visuals</h3>
<dl> 
<dt>&quot;$bool = visual_is_dynamic ($X, $visual_id)&quot;</dt> 
 
<dt>&quot;$bool = visual_class_is_dynamic ($X, $visual_class)&quot;</dt> 
<dd>Return true if the given visual is dynamic, meaning colormap entries on it can be changed to change the colour of a given pixel value. <p>$visual_id is one of the visual ID numbers, ie. one of the keys in &quot;$X-&gt;{'visuals'}&quot;. Or $visual_class is a VisualClass string like &quot;PseudoColor&quot; or corresponding integer such as 3.</p> </dd>
</dl> <h3>Window Info</h3>
<dl> 
<dt>&quot;($width, $height) = window_size ($X, $window)&quot;</dt> 
 
<dt>&quot;$visual_id = window_visual ($X, $window)&quot;</dt> 
<dd>Return the size or visual ID of a given window. <p>$window is an integer XID on $X. If it's one of the root windows then the return values are from the screen info hash in $X, otherwise the server is queried with GetGeometry() (for the size) or GetWindowAttributes() (for the visual).</p> <p>These functions are handy when there's a good chance $window might be a root window and therefore not need a server round trip.</p> </dd> 
<dt>&quot;@atoms = get_property_atoms($X, $window, $property)&quot;</dt> 
<dd>Get from $window (integer XID) a list-of-atoms property $property (atom integer). The return is a list of atom integers, possibly an empty list. If $property doesn't exist or is not atoms then return an empty list.</dd> 
<dt>&quot;set_property_atoms($X, $window, $property, @atoms)&quot;</dt> 
<dd>Set on $window (integer XID) a list-of-atoms property $property (atom integer) as the given list of @atoms (possibly empty).</dd>
</dl> <h3>Colour Parsing</h3>
<dl> 
<dt>&quot;($red16, $green16, $blue16) = hexstr_to_rgb($str)&quot;</dt> 
<dd>Parse a given RGB colour string like &quot;#FF00FF&quot; into 16-bit red, green, blue components. The return values are always in the range 0 to 65535. The strings recognised are 1, 2, 3 or 4 digit hex.  <pre>    #RGB
    #RRGGBB
    #RRRGGGBBB
    #RRRRGGGGBBBB
    </pre> <p>If $str is unrecognised then the return is an empty list, so for instance</p>  <pre>    my @rgb = hexstr_to_rgb($str)
      or die &quot;Unrecognised colour: $str&quot;;
    </pre> <p>The digits of the 1, 2 and 3 forms are replicated as necessary to give a 16-bit range. For example 3-digit style &quot;#321FFF000&quot; gives return values 0x3213, 0xFFFF, 0. Or 1-digit &quot;#F0F&quot; is 0xFFFF, 0, 0xFFFF. Notice &quot;F&quot; expands to 0xFFFF so an &quot;F&quot;, &quot;FF&quot; or &quot;FFF&quot; all mean full saturation the same as a 4-digit &quot;FFFF&quot;.</p> <p>Would it be worth recognising the Xcms style &quot;rgb:RR/GG/BB&quot;? Perhaps that's best left to full Xcms, or general colour conversion modules. The X11R6 <a href="/docs/linux/man/7-x/">X</a>(7) man page describes the &quot;rgb:&quot; form, but just &quot;#&quot; is much more common.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>X11::Protocol, X11::Protocol::GrabServer</p>
<p>Color::Library (many named colours), Convert::Color, Graphics::Color (Moose based) for more colour parsing</p>
<p>X11::AtomConstants, X11::CursorFont</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/x11-protocol-other/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2017, 2019 Kevin Ryde</p>
<p>X11-Protocol-Other is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>X11-Protocol-Other is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with X11-Protocol-Other. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>

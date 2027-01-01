---
title: "m17nFrame(3)"
name: "m17nframe"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nframe/"
description: "m17nFrame_-_F – – A frame is an object corresponding to the graphic device."
---

<p>m17nFrame_-_F – - A <i>frame</i> is an object corresponding to the graphic device.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>MFrame * mframe (MPlist *plist)
Create a new frame. void * mframe_get_prop (MFrame *frame, MSymbol key)</code></pre><h3>Variables</h3><p>MFrame * mframe_default The default frame.</p><h3>Variables: Keys of frame parameter</h3><p>These are the symbols to use in a parameter to create a frame. See the function mframe() for details.</p><p>Mdevice, Mdisplay, Mscreen, Mdrawable, Mdepth, and Mcolormap are also keys of a frame property.</p><p>MSymbol Mdevice MSymbol Mdisplay MSymbol Mscreen MSymbol Mdrawable MSymbol Mdepth MSymbol Mcolormap MSymbol Mwidget MSymbol Mgd</p><h3>Variables: Keys of frame property</h3><p>These are the symbols to use as an argument to the function mframe_get_prop().</p><p>MSymbol Mfont MSymbol Mfont_width MSymbol Mfont_ascent MSymbol Mfont_descent</p><h2>Detailed Description</h2>
<p>A <i>frame</i> is an object corresponding to the graphic device.</p>
<p>A <i>frame</i> is an object of the type <b>MFrame</b> to hold various information about each display/input device. Almost all m17n GUI functions require a pointer to a frame as an argument.</p>
 <h2>Variable Documentation</h2> <h3>MSymbol Mdevice</h3> <h3>MSymbol Mdisplay</h3> <h3>MSymbol Mscreen</h3> <h3>MSymbol Mdrawable</h3> <h3>MSymbol Mdepth</h3> <h3>MSymbol Mcolormap</h3> <h3>MSymbol Mwidget</h3> <h3>MSymbol Mgd</h3> <h3>MSymbol Mfont</h3> <h3>MSymbol Mfont_width</h3> <h3>MSymbol Mfont_ascent</h3> <h3>MSymbol Mfont_descent</h3> <h3><b>MFrame</b>* mframe_default</h3>
<p>The default frame. The external variable <b>mframe_default</b> contains a pointer to the default frame that is created by the first call of <b>mframe()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>

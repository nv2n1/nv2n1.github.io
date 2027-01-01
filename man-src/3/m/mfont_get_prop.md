---
title: "mfont_get_prop(3)"
name: "mfont_get_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfont_get_prop/"
description: "mfont_get_prop –"
---

<p>mfont_get_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mfont_get_prop (MFont * font, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<p>Get a property value of a font. The <b>mfont_get_prop()</b> function gets the value of <b>key</b> property of font <b>font</b>. <b>key</b> must be one of the following symbols:</p>
<p>Mfoundry, Mfamily, Mweight, Mstyle, Mstretch, Madstyle, Mregistry, Msize, Mresolution, Mspacing.</p>
<p>If <b>font</b> is a return value of <b>mfont_find()</b>, <b>key</b> can also be one of the following symbols:</p>
<p><b>Mfont_ascent</b>, <b>Mfont_descent</b>, <b>Mmax_advance</b>.</p> <h2>RETURN VALUE</h2>
<p>If <b>key</b> is Mfoundry, Mfamily, Mweight, Mstyle, Mstretch, Madstyle, Mregistry, or Mspacing, this function returns the corresponding value as a symbol. If the font does not have <b>key</b> property, it returns Mnil. If <b>key</b> is Msize, Mresolution, <b>Mfont_ascent</b>, Mfont_descent, or <b>Mmax_advance</b>, this function returns the corresponding value as an integer. If the font does not have <b>key</b> property, it returns 0. If <b>key</b> is something else, it returns NULL and assigns an error code to the external variable <b>merror_code</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>

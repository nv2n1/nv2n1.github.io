---
title: "mframe_get_prop(3)"
name: "mframe_get_prop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mframe_get_prop/"
description: "mframe_get_prop –"
---

<p>mframe_get_prop –</p>

 <h2>SYNOPSIS</h2>
<pre><code>void* mframe_get_prop (MFrame * frame, MSymbol key)</code></pre><h2>DESCRIPTION</h2>
<pre>@brief Return property value of frame.
The mframe_get_prop() function returns a value of property @b key
of frame @b frame.  The valid keys and the corresponding return
values are as follows.
</pre>

<pre>        key             type of value   meaning of value
        ---             -------------   ----------------
        Mface           MFace *         The default face.
        Mfont           MFont *         The default font.
        Mfont_width     int             Width of the default font.
        Mfont_ascent    int             Ascent of the default font.
        Mfont_descent   int             Descent of the default font.</pre>

<pre>In the m17n-X library, the followings are also accepted.
</pre>

<pre>        key             type of value   meaning of value
        ---             -------------   ----------------
        Mdisplay        Display *       Display associated with the frame.
        Mscreen         int             Screen number of a screen associated
                                        with the frame.
        Mcolormap       Colormap        Colormap of the frame.
        Mdepth          unsigned        Depth of the frame.
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>

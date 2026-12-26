---
title: "xstorenamedcolor(3)"
name: "xstorenamedcolor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xstorenamedcolor/"
description: "XStoreColors, XStoreColor, XStoreNamedColor – set colors"
---

<p>XStoreColors, XStoreColor, XStoreNamedColor – set colors</p> <h2>SYNTAX</h2>
<p>int XStoreColors(Display *<i>display</i>, Colormap <i>colormap</i>, XColor <i>color</i>[], int <i>ncolors</i>);</p>
<p>int XStoreColor(Display *<i>display</i>, Colormap <i>colormap</i>, XColor *<i>color</i>);</p>
<p>int XStoreNamedColor(Display *<i>display</i>, Colormap <i>colormap</i>, _Xconst char *<i>color</i>, unsigned long <i>pixel</i>, int <i>flags</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>color</i></dt> 
<dd>Specifies the pixel and RGB values or the color name string (for example, red).</dd> 
<dt><i>color</i></dt> 
<dd>Specifies an array of color definition structures to be stored.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>flags</i></dt> 
<dd>Specifies which red, green, and blue components are set.</dd> 
<dt><i>ncolors</i></dt> 
<dd>Specifies the number of <b>XColor</b> structures in the color definition array.</dd> 
<dt><i>pixel</i></dt> 
<dd>Specifies the entry in the colormap.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XStoreColors</b> function changes the colormap entries of the pixel values specified in the pixel members of the <b>XColor</b> structures. You specify which color components are to be changed by setting <b>DoRed</b>, <b>DoGreen</b>, and/or <b>DoBlue</b> in the flags member of the <b>XColor</b> structures. If the colormap is an installed map for its screen, the changes are visible immediately. <b>XStoreColors</b> changes the specified pixels if they are allocated writable in the colormap by any client, even if one or more pixels generates an error. If a specified pixel is not a valid index into the colormap, a <b>BadValue</b> error results. If a specified pixel either is unallocated or is allocated read-only, a <b>BadAccess</b> error results. If more than one pixel is in error, the one that gets reported is arbitrary.</p>
<p><b>XStoreColors</b> can generate <b>BadAccess</b>, <b>BadColor</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XStoreColor</b> function changes the colormap entry of the pixel value specified in the pixel member of the <b>XColor</b> structure. You specified this value in the pixel member of the <b>XColor</b> structure. This pixel value must be a read/write cell and a valid index into the colormap. If a specified pixel is not a valid index into the colormap, a <b>BadValue</b> error results. <b>XStoreColor</b> also changes the red, green, and/or blue color components. You specify which color components are to be changed by setting <b>DoRed</b>, <b>DoGreen</b>, and/or <b>DoBlue</b> in the flags member of the <b>XColor</b> structure. If the colormap is an installed map for its screen, the changes are visible immediately.</p>
<p><b>XStoreColor</b> can generate <b>BadAccess</b>, <b>BadColor</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XStoreNamedColor</b> function looks up the named color with respect to the screen associated with the colormap and stores the result in the specified colormap. The pixel argument determines the entry in the colormap. The flags argument determines which of the red, green, and blue components are set. You can set this member to the bitwise inclusive OR of the bits <b>DoRed</b>, <b>DoGreen</b>, and <b>DoBlue</b>. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. If the specified pixel is not a valid index into the colormap, a <b>BadValue</b> error results. If the specified pixel either is unallocated or is allocated read-only, a <b>BadAccess</b> error results.</p>
<p><b>XStoreNamedColor</b> can generate <b>BadAccess</b>, <b>BadColor</b>, <b>BadName</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to free a color map entry that it did not already allocate.</dd> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to store into a read-only color map entry.</dd> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadName</b></dt> 
<dd>A font or color of the specified name does not exist.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xalloccolor/">XAllocColor</a></b>(3), <b><a href="/docs/linux/man/3-xcreatecolormap/">XCreateColormap</a></b>(3), <b><a href="/docs/linux/man/3-xquerycolor/">XQueryColor</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

---
title: "xcmsstorecolors(3)"
name: "xcmsstorecolors"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmsstorecolors/"
description: "XcmsStoreColor, XcmsStoreColors – set colors"
---

<p>XcmsStoreColor, XcmsStoreColors – set colors</p> <h2>SYNTAX</h2>
<p>Status XcmsStoreColor(Display *<i>display</i>, Colormap <i>colormap</i>, XcmsColor *<i>color</i>);</p>
<p>Status XcmsStoreColors(Display *<i>display</i>, Colormap <i>colormap</i>, XcmsColor *<i>colors</i>, unsigned <i>ncolors</i>, Bool *<i>compression_flags_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>color</i></dt> 
<dd>Specifies the color cell and the color to store. Values specified in this <b>XcmsColor</b> structure remain unchanged on return.</dd> 
<dt><i>colors</i></dt> 
<dd>Specifies the color specification array of <b>XcmsColor</b> structures, each specifying a color cell and the color to store in that cell. Values specified in the array remain unchanged upon return.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd> 
<dt><i>compression_flags_return</i></dt> 
<dd>Returns an array of Boolean values indicating compression status. If a non-NULL pointer is supplied, each element of the array is set to <b>True</b> if the corresponding color was compressed and <b>False</b> otherwise. Pass NULL if the compression status is not useful.</dd> 
<dt><i>ncolors</i></dt> 
<dd>Specifies the number of <b>XcmsColor</b> structures in the color-specification array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsStoreColor</b> function converts the color specified in the <b>XcmsColor</b> structure into RGB values. It then uses this RGB specification in an <b>XColor</b> structure, whose three flags (<b>DoRed</b>, <b>DoGreen</b>, and <b>DoBlue</b>) are set, in a call to <b>XStoreColor</b> to change the color cell specified by the pixel member of the <b>XcmsColor</b> structure. This pixel value must be a valid index for the specified colormap, and the color cell specified by the pixel value must be a read/write cell. If the pixel value is not a valid index, a <b>BadValue</b> error results. If the color cell is unallocated or is allocated read-only, a <b>BadAccess</b> error results. If the colormap is an installed map for its screen, the changes are visible immediately.</p>
<p>Note that <b>XStoreColor</b> has no return value; therefore, an <b>XcmsSuccess</b> return value from this function indicates that the conversion to RGB succeeded and the call to <b>XStoreColor</b> was made. To obtain the actual color stored, use <b>XcmsQueryColor</b>. Because of the screen's hardware limitations or gamut compression, the color stored in the colormap may not be identical to the color specified.</p>
<p><b>XcmsStoreColor</b> can generate <b>BadAccess</b>, <b>BadColor</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XcmsStoreColors</b> function converts the colors specified in the array of <b>XcmsColor</b> structures into RGB values and then uses these RGB specifications in <b>XColor</b> structures, whose three flags (<b>DoRed</b>, <b>DoGreen</b>, and <b>DoBlue</b>) are set, in a call to <b>XStoreColors</b> to change the color cells specified by the pixel member of the corresponding <b>XcmsColor</b> structure. Each pixel value must be a valid index for the specified colormap, and the color cell specified by each pixel value must be a read/write cell. If a pixel value is not a valid index, a <b>BadValue</b> error results. If a color cell is unallocated or is allocated read-only, a <b>BadAccess</b> error results. If more than one pixel is in error, the one that gets reported is arbitrary. If the colormap is an installed map for its screen, the changes are visible immediately.</p>
<p>Note that <b>XStoreColors</b> has no return value; therefore, an <b>XcmsSuccess</b> return value from this function indicates that conversions to RGB succeeded and the call to <b>XStoreColors</b> was made. To obtain the actual colors stored, use <b>XcmsQueryColors</b>. Because of the screen's hardware limitations or gamut compression, the colors stored in the colormap may not be identical to the colors specified.</p>
<p><b>XcmsStoreColors</b> can generate <b>BadAccess</b>, <b>BadColor</b>, and <b>BadValue</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to free a color map entry that it did not already allocate.</dd> 
<dt><b>BadAccess</b></dt> 
<dd>A client attempted to store into a read-only color map entry.</dd> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcmsalloccolor/">XcmsAllocColor</a></b>(3), <b><a href="/docs/linux/man/3-xcmsquerycolor/">XcmsQueryColor</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

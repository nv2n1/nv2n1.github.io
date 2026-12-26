---
title: "xcmslookupcolor(3)"
name: "xcmslookupcolor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmslookupcolor/"
description: "XcmsQueryColor, XcmsQueryColors, XcmsLookupColor – obtain color values"
---

<p>XcmsQueryColor, XcmsQueryColors, XcmsLookupColor – obtain color values</p> <h2>SYNTAX</h2>
<p>Status XcmsQueryColor(Display *<i>display</i>, Colormap <i>colormap</i>, XcmsColor *<i>color_in_out</i>, XcmsColorFormat <i>result_format</i>);</p>
<p>Status XcmsQueryColors(Display *<i>display</i>, Colormap <i>colormap</i>, XcmsColor <i>colors_in_out</i>[], unsigned int <i>ncolors</i>, XcmsColorFormat <i>result_format</i>);</p>
<p>Status XcmsLookupColor(Display *<i>display</i>, Colormap <i>colormap</i>, _Xconst char *<i>color_string</i>, XcmsColor *<i>color_exact_return</i>, XcmsColor *<i>color_screen_return</i>, XcmsColorFormat <i>result_format</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd> 
<dt><i>color_exact_return</i></dt> 
<dd>Returns the color specification parsed from the color string or parsed from the corresponding string found in a color-name database.</dd> 
<dt><i>color_in_out</i></dt> 
<dd>Specifies the pixel member that indicates the color cell to query. The color specification stored for the color cell is returned in this <b>XcmsColor</b> structure.</dd> 
<dt><i>color_screen_return</i></dt> 
<dd>Returns the color that can be reproduced on the screen.</dd> 
<dt><i>color_string</i></dt> 
<dd>Specifies the color string.</dd> 
<dt><i>result_format</i></dt> 
<dd>Specifies the color format for the returned color specifications (color_screen_return and color_exact_return arguments). If the format is <b>XcmsUndefinedFormat</b> and the color string contains a numerical color specification, the specification is returned in the format used in that numerical color specification. If the format is <b>XcmsUndefinedFormat</b> and the color string contains a color name, the specification is returned in the format used to store the color in the database.</dd> 
<dt><i>ncolors</i></dt> 
<dd>Specifies the number of <b>XcmsColor</b> structures in the color-specification array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsQueryColor</b> function obtains the RGB value for the pixel value in the pixel member of the specified <b>XcmsColor</b> structure and then converts the value to the target format as specified by the result_format argument. If the pixel is not a valid index in the specified colormap, a <b>BadValue</b> error results. The <b>XcmsQueryColors</b> function obtains the RGB values for pixel values in the pixel members of <b>XcmsColor</b> structures and then converts the values to the target format as specified by the result_format argument. If a pixel is not a valid index into the specified colormap, a <b>BadValue</b> error results. If more than one pixel is in error, the one that gets reported is arbitrary.</p>
<p><b>XcmsQueryColor</b> and <b>XcmsQueryColors</b> can generate <b>BadColor</b> and <b>BadValue</b> errors.</p>
<p>The <b>XcmsLookupColor</b> function looks up the string name of a color with respect to the screen associated with the specified colormap. It returns both the exact color values and the closest values provided by the screen with respect to the visual type of the specified colormap. The values are returned in the format specified by result_format. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. <b>XcmsLookupColor</b> returns <b>XcmsSuccess</b> or <b>XcmsSuccessWithCompression</b> if the name is resolved; otherwise, it returns <b>XcmsFailure</b>. If <b>XcmsSuccessWithCompression</b> is returned, the color specification returned in color_screen_return is the result of gamut compression.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcmsalloccolor/">XcmsAllocColor</a></b>(3), <b><a href="/docs/linux/man/3-xcmsstorecolor/">XcmsStoreColor</a></b>(3), <b><a href="/docs/linux/man/3-xquerycolor/">XQueryColor</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

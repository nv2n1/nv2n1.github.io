---
title: "xcmsallocnamedcolor(3)"
name: "xcmsallocnamedcolor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmsallocnamedcolor/"
description: "XcmsAllocColor, XcmsAllocNamedColor – allocate colors"
---

<p>XcmsAllocColor, XcmsAllocNamedColor – allocate colors</p> <h2>SYNTAX</h2>
<p>Status XcmsAllocColor(Display *<i>display</i>, Colormap <i>colormap</i>, XcmsColor *<i>color_in_out</i>, XcmsColorFormat <i>result_format</i>);</p>
<p>Status XcmsAllocNamedColor(Display *<i>display</i>, Colormap <i>colormap</i>, _Xconst char *<i>color_string</i>, XcmsColor *<i>color_screen_return</i>, XcmsColor *<i>color_exact_return</i>, XcmsColorFormat <i>result_format</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd> 
<dt><i>color_exact_return</i></dt> 
<dd>Returns the color specification parsed from the color string or parsed from the corresponding string found in a color-name database.</dd> 
<dt><i>color_in_out</i></dt> 
<dd>Specifies the color to allocate and returns the pixel and color that is actually used in the colormap.</dd> 
<dt><i>color_screen_return</i></dt> 
<dd>Returns the pixel value of the color cell and color specification that actually is stored for that cell. Specifies the color string whose color definition structure is to be returned.</dd> 
<dt><i>result_format</i></dt> 
<dd>Specifies the color format for the returned color specification.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsAllocColor</b> function is similar to <b>XAllocColor</b> except the color can be specified in any format. The <b>XcmsAllocColor</b> function ultimately calls <b>XAllocColor</b> to allocate a read-only color cell (colormap entry) with the specified color. <b>XcmsAllocColor</b> first converts the color specified to an RGB value and then passes this to <b>XAllocColor</b>. <b>XcmsAllocColor</b> returns the pixel value of the color cell and the color specification actually allocated. This returned color specification is the result of converting the RGB value returned by <b>XAllocColor</b> into the format specified with the result_format argument. If there is no interest in a returned color specification, unnecessary computation can be bypassed if result_format is set to <b>XcmsRGBFormat</b>. The corresponding colormap cell is read-only. If this routine returns <b>XcmsFailure</b>, the color_in_out color specification is left unchanged.</p>
<p><b>XcmsAllocColor</b> can generate a <b>BadColor</b> errors.</p>
<p>The <b>XcmsAllocNamedColor</b> function is similar to <b>XAllocNamedColor</b> except that the color returned can be in any format specified. This function ultimately calls <b>XAllocColor</b> to allocate a read-only color cell with the color specified by a color string. The color string is parsed into an <b>XcmsColor</b> structure (see <b>XcmsLookupColor</b>), converted to an RGB value, and finally passed to <b>XAllocColor</b>. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter.</p>
<p>This function returns both the color specification as a result of parsing (exact specification) and the actual color specification stored (screen specification). This screen specification is the result of converting the RGB value returned by <b>XAllocColor</b> into the format specified in result_format. If there is no interest in a returned color specification, unnecessary computation can be bypassed if result_format is set to <b>XcmsRGBFormat</b>. If color_screen_return and color_exact_return point to the same structure, the pixel field will be set correctly, but the color values are undefined.</p>
<p><b>XcmsAllocNamedColor</b> can generate a <b>BadColor</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcmsquerycolor/">XcmsQueryColor</a></b>(3), <b><a href="/docs/linux/man/3-xcmsstorecolor/">XcmsStoreColor</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

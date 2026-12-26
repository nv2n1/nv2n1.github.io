---
title: "xcmscreateccc(3)"
name: "xcmscreateccc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmscreateccc/"
description: "XcmsCreateCCC, XcmsFreeCCC – creating and destroying CCCs"
---

<p>XcmsCreateCCC, XcmsFreeCCC – creating and destroying CCCs</p> <h2>SYNTAX</h2>
<p>XcmsCCC XcmsCreateCCC(Display *<i>display</i>, int <i>screen_number</i>, Visual *<i>visual</i>, XcmsColor *<i>client_white_point</i>, XcmsCompressionProc <i>compression_proc</i>, XPointer <i>compression_client_data</i>, XcmsWhiteAdjustProc <i>white_adjust_proc</i>, XPointer <i>white_adjust_client_data</i>);</p>
<p>void XcmsFreeCCC(XcmsCCC <i>ccc</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>ccc</i></dt> 
<dd>Specifies the CCC.</dd> 
<dt><i>client_white_point</i></dt> 
<dd>Specifies the Client White Point. If NULL is specified, the Client White Point is to be assumed to be the same as the Screen White Point. Note that the pixel member is ignored.</dd> 
<dt><i>compression_client_data</i></dt> 
<dd>Specifies client data for use by the gamut compression procedure or NULL.</dd> 
<dt><i>compression_proc</i></dt> 
<dd>Specifies the gamut compression procedure that is to be applied when a color lies outside the screen's color gamut. If NULL is specified and a function using this CCC must convert a color specification to a device-dependent format and encounters a color that lies outside the screen's color gamut, that function will return <b>XcmsFailure</b>.</dd> 
<dt><i>screen_number</i></dt> 
<dd>Specifies the appropriate screen number on the host server.</dd> 
<dt><i>visual</i></dt> 
<dd>Specifies the visual type.</dd> 
<dt><i>white_adjust_client_data</i></dt> 
<dd>Specifies client data for use with the white point adjustment procedure or NULL.</dd> 
<dt><i>white_adjust_proc</i></dt> 
<dd>Specifies the white adjustment procedure that is to be applied when the Client White Point differs from the Screen White Point. NULL indicates that no white point adjustment is desired.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsCreateCCC</b> function creates a CCC for the specified display, screen, and visual.</p>
<p>The <b>XcmsFreeCCC</b> function frees the memory used for the specified CCC. Note that default CCCs and those currently associated with colormaps are ignored.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-displayofccc/">DisplayOfCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmscccofcolormap/">XcmsCCCOfColormap</a></b>(3), <b><a href="/docs/linux/man/3-xcmsconvertcolors/">XcmsConvertColors</a></b>(3), <b><a href="/docs/linux/man/3-xcmsdefaultccc/">XcmsDefaultCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmssetwhitepoint/">XcmsSetWhitePoint</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

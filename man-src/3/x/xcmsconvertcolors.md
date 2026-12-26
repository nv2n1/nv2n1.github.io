---
title: "xcmsconvertcolors(3)"
name: "xcmsconvertcolors"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmsconvertcolors/"
description: "XcmsConvertColors – convert CCC color specifications"
---

<p>XcmsConvertColors – convert CCC color specifications</p> <h2>SYNTAX</h2>
<p>Status XcmsConvertColors(XcmsCCC <i>ccc</i>, XcmsColor <i>colors_in_out</i>[], unsigned int <i>ncolors</i>, XcmsColorFormat <i>target_format</i>, Bool <i>compression_flags_return</i>[]);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ccc</i></dt> 
<dd>Specifies the CCC. If Conversion is between device-independent color spaces only (for example, TekHVC to CIELuv), the CCC is necessary only to specify the Client White Point.</dd> 
<dt><i>colors_in_out</i></dt> 
<dd>Specifies an array of color specifications. Pixel members are ignored and remain unchanged upon return.</dd> 
<dt><i>compression_flags_return</i></dt> 
<dd>Returns an array of Boolean values indicating compression status. If a non-NULL pointer is supplied, each element of the array is set to <b>True</b> if the corresponding color was compressed and <b>False</b> otherwise. Pass NULL if the compression status is not useful.</dd> 
<dt><i>ncolors</i></dt> 
<dd>Specifies the number of <b>XcmsColor</b> structures in the color-specification array.</dd> 
<dt><i>target_format</i></dt> 
<dd>Specifies the target color specification format.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsConvertColors</b> function converts the color specifications in the specified array of <b>XcmsColor</b> structures from their current format to a single target format, using the specified CCC. When the return value is <b>XcmsFailure</b>, the contents of the color specification array are left unchanged.</p>
<p>The array may contain a mixture of color specification formats (for example, 3 CIE XYZ, 2 CIE Luv, and so on). When the array contains both device-independent and device-dependent color specifications and the target_format argument specifies a device-dependent format (for example, <b>XcmsRGBiFormat</b>, <b>XcmsRGBFormat</b>), all specifications are converted to CIE XYZ format and then to the target device-dependent format.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-displayofccc/">DisplayOfCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmscccofcolormap/">XcmsCCCOfColormap</a></b>(3), <b><a href="/docs/linux/man/3-xcmscreateccc/">XcmsCreateCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmsdefaultccc/">XcmsDefaultCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmssetwhitepoint/">XcmsSetWhitePoint</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

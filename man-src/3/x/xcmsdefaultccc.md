---
title: "xcmsdefaultccc(3)"
name: "xcmsdefaultccc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmsdefaultccc/"
description: "XcmsDefaultCCC – obtain the default CCC for a screen"
---

<p>XcmsDefaultCCC – obtain the default CCC for a screen</p> <h2>SYNTAX</h2>
<p>XcmsCCC XcmsDefaultCCC(Display *<i>display</i>, int <i>screen_number</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>screen_number</i></dt> 
<dd>Specifies the appropriate screen number on the host server.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsDefaultCCC</b> function returns the default CCC for the specified screen. Its visual is the default visual of the screen. Its initial gamut compression and white point adjustment procedures as well as the associated client data are implementation specific.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-displayofccc/">DisplayOfCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmscccofcolormap/">XcmsCCCOfColormap</a></b>(3), <b><a href="/docs/linux/man/3-xcmsconvertcolors/">XcmsConvertColors</a></b>(3), <b><a href="/docs/linux/man/3-xcmscreateccc/">XcmsCreateCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmssetwhitepoint/">XcmsSetWhitePoint</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

---
title: "screenwhitepointofccc(3)"
name: "screenwhitepointofccc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-screenwhitepointofccc/"
description: "DisplayOfCCC, VisualOfCCC, ScreenNumberOfCCC, ScreenWhitePointOfCCC, ClientWhitePointOfCCC – Color Conversion Context macros"
---

<p>DisplayOfCCC, VisualOfCCC, ScreenNumberOfCCC, ScreenWhitePointOfCCC, ClientWhitePointOfCCC – Color Conversion Context macros</p> <h2>SYNTAX</h2>
<p>Display *DisplayOfCCC(XcmsCCC <i>ccc</i>);</p>
<p>Visual *VisualOfCCC(XcmsCCC <i>ccc</i>);</p>
<p>int ScreenNumberOfCCC(XcmsCCC <i>ccc</i>);</p>
<p>XcmsColor *ScreenWhitePointOfCCC(XcmsCCC <i>ccc</i>);</p>
<p>XcmsColor *ClientWhitePointOfCCC(XcmsCCC <i>ccc</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ccc</i></dt> 
<dd>Specifies the CCC.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>DisplayOfCCC</b> macro returns the display associated with the specified CCC.</p>
<p>The <b>VisualOfCCC</b> macro returns the visual associated with the specified CCC.</p>
<p>The <b>ScreenNumberOfCCC</b> macro returns the number of the screen associated with the specified CCC.</p>
<p>The <b>ScreenWhitePointOfCCC</b> macro returns the screen white point of the screen associated with the specified CCC.</p>
<p>The <b>ClientWhitePointOfCCC</b> macro returns the client white point of the screen associated with the specified CCC.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcmscccofcolormap/">XcmsCCCOfColormap</a></b>(3), <b><a href="/docs/linux/man/3-xcmsconvertcolors/">XcmsConvertColors</a></b>(3), <b><a href="/docs/linux/man/3-xcmscreateccc/">XcmsCreateCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmsdefaultccc/">XcmsDefaultCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmssetwhitepoint/">XcmsSetWhitePoint</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

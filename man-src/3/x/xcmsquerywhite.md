---
title: "xcmsquerywhite(3)"
name: "xcmsquerywhite"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmsquerywhite/"
description: "XcmsQueryBlack, XcmsQueryBlue, XcmsQueryGreen, XcmsQueryRed, XcmsQueryWhite – obtain black, blue, green, red, and white CCC color specifications"
---

<p>XcmsQueryBlack, XcmsQueryBlue, XcmsQueryGreen, XcmsQueryRed, XcmsQueryWhite – obtain black, blue, green, red, and white CCC color specifications</p> <h2>SYNTAX</h2>
<p>Status XcmsQueryBlack(XcmsCCC <i>ccc</i>, XcmsColorFormat <i>target_format</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsQueryBlue(XcmsCCC <i>ccc</i>, XcmsColorFormat <i>target_format</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsQueryGreen(XcmsCCC <i>ccc</i>, XcmsColorFormat <i>target_format</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsQueryRed(XcmsCCC <i>ccc</i>, XcmsColorFormat <i>target_format</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsQueryWhite(XcmsCCC <i>ccc</i>, XcmsColorFormat <i>target_format</i>, XcmsColor *<i>color_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ccc</i></dt> 
<dd>Specifies the CCC. Note that the CCC's Client White Point and White Point Adjustment procedures are ignored.</dd> 
<dt><i>color_return</i></dt> 
<dd>Returns the color specification in the specified target format. The white point associated with the returned color specification is the Screen White Point. The value returned in the pixel member is undefined.</dd> 
<dt><i>target_format</i></dt> 
<dd>Specifies the target color specification format.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsQueryBlack</b> function returns the color specification in the specified target format for zero-intensity red, green, and blue.</p>
<p>The <b>XcmsQueryBlue</b> function returns the color specification in the specified target format for full-intensity blue while red and green are zero.</p>
<p>The <b>XcmsQueryGreen</b> function returns the color specification in the specified target format for full-intensity green while red and blue are zero.</p>
<p>The <b>XcmsQueryRed</b> function returns the color specification in the specified target format for full-intensity red while green and blue are zero.</p>
<p>The <b>XcmsQueryWhite</b> function returns the color specification in the specified target format for full-intensity red, green, and blue.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcmscielabquerymaxc/">XcmsCIELabQueryMaxC</a></b>(3), <b><a href="/docs/linux/man/3-xcmscieluvquerymaxc/">XcmsCIELuvQueryMaxC</a></b>(3), <b><a href="/docs/linux/man/3-xcmstekhvcquerymaxc/">XcmsTekHVCQueryMaxC</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

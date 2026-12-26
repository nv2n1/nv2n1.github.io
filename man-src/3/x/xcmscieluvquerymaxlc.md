---
title: "xcmscieluvquerymaxlc(3)"
name: "xcmscieluvquerymaxlc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmscieluvquerymaxlc/"
description: "XcmsCIELuvQueryMaxC, XcmsCIELuvQueryMaxL, XcmsCIELuvQueryMaxLC, XcmsCIELuvQueryMinL – obtain the CIE L*u*v* coordinates"
---

<p>XcmsCIELuvQueryMaxC, XcmsCIELuvQueryMaxL, XcmsCIELuvQueryMaxLC, XcmsCIELuvQueryMinL – obtain the CIE L*u*v* coordinates</p> <h2>SYNTAX</h2>
<p>Status XcmsCIELuvQueryMaxC(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue_angle</i>, XcmsFloat <i>L_star</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsCIELuvQueryMaxL(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue_angle</i>, XcmsFloat <i>chroma</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsCIELuvQueryMaxLC(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue_angle</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsCIELuvQueryMinL(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue_angle</i>, XcmsFloat <i>chroma</i>, XcmsColor *<i>color_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ccc</i></dt> 
<dd>Specifies the CCC. Note that the CCC's Client White Point and White Point Adjustment procedures are ignored.</dd> 
<dt><i>chroma</i></dt> 
<dd>Specifies the chroma at which to find maximum lightness (MaxL) or minimum lightness (MinL).</dd> 
<dt><i>color_return</i></dt> 
<dd>Returns the CIE L*u*v* coordinates of maximum chroma (MaxC and MaxLC), maximum lightness (MaxL), or minimum lightness (MinL) displayable by the screen for the given hue angle and lightness (MaxC), hue angle and chroma (MaxL and MinL), or hue angle (MaxLC). The white point associated with the returned color specification is the Screen White Point. The value returned in the pixel member is undefined.</dd> 
<dt><i>hue_angle</i></dt> 
<dd>Specifies the hue angle (in degrees) at which to find maximum chroma (MaxC and MaxLC), maximum lightness (MaxL), or minimum lightness (MinL).</dd> 
<dt><i>L_star</i></dt> 
<dd>Specifies the lightness (L*) at which to find maximum chroma (MaxC) or maximum lightness (MaxL).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsCIELuvQueryMaxC</b> function, given a hue angle and lightness, finds the point of maximum chroma displayable by the screen. It returns this point in CIE L*u*v* coordinates.</p>
<p>The <b>XcmsCIELuvQueryMaxL</b> function, given a hue angle and chroma, finds the point in CIE L*u*v* color space of maximum lightness (L*) displayable by the screen. It returns this point in CIE L*u*v* coordinates. An <b>XcmsFailure</b> return value usually indicates that the given chroma is beyond maximum for the given hue angle.</p>
<p>The <b>XcmsCIELuvQueryMaxLC</b> function, given a hue angle, finds the point of maximum chroma displayable by the screen. It returns this point in CIE L*u*v* coordinates.</p>
<p>The <b>XcmsCIELuvQueryMinL</b> function, given a hue angle and chroma, finds the point of minimum lightness (L*) displayable by the screen. It returns this point in CIE L*u*v* coordinates. An <b>XcmsFailure</b> return value usually indicates that the given chroma is beyond maximum for the given hue angle.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcmscielabquerymaxc/">XcmsCIELabQueryMaxC</a></b>(3), <b><a href="/docs/linux/man/3-xcmstekhvcquerymaxc/">XcmsTekHVCQueryMaxC</a></b>(3), <b><a href="/docs/linux/man/3-xcmsqueryblack/">XcmsQueryBlack</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

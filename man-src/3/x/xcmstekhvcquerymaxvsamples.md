---
title: "xcmstekhvcquerymaxvsamples(3)"
name: "xcmstekhvcquerymaxvsamples"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmstekhvcquerymaxvsamples/"
description: "XcmsTekHVCQueryMaxC, XcmsTekHVCQueryMaxV, XcmsTekHVCQueryMaxVC, XcmsTekHVCQueryMaxVSamples, XcmsTekHVCQueryMinV – obtain the TekHVC coordinates"
---

<p>XcmsTekHVCQueryMaxC, XcmsTekHVCQueryMaxV, XcmsTekHVCQueryMaxVC, XcmsTekHVCQueryMaxVSamples, XcmsTekHVCQueryMinV – obtain the TekHVC coordinates</p> <h2>SYNTAX</h2>
<p>Status XcmsTekHVCQueryMaxC(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue</i>, XcmsFloat <i>value</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsTekHVCQueryMaxV(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue</i>, XcmsFloat <i>chroma</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsTekHVCQueryMaxVC(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue</i>, XcmsColor *<i>color_return</i>);</p>
<p>Status XcmsTekHVCQueryMaxVSamples(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue</i>, XcmsColor <i>colors_return[]</i>, unsigned int <i>nsamples</i>);</p>
<p>Status XcmsTekHVCQueryMinV(XcmsCCC <i>ccc</i>, XcmsFloat <i>hue</i>, XcmsFloat <i>chroma</i>, XcmsColor *<i>color_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ccc</i></dt> 
<dd>Specifies the CCC. Note that the CCC's Client White Point and White Point Adjustment procedures are ignored.</dd> 
<dt><i>chroma</i></dt> 
<dd>Specifies the chroma at which to find maximum Value (MaxV).</dd> 
<dt><i>colors_return</i></dt> 
<dd>Returns nsamples of color specifications in XcmsTekHVC such that the Chroma is the maximum attainable for the Value and Hue. The white point associated with the returned color specification is the Screen White Point. The value returned in the pixel member is undefined.</dd> 
<dt><i>color_return</i></dt> 
<dd>Returns the maximum Chroma along with the actual Hue and Value (MaxC), maximum Value along with the Hue and Chroma (MaxV), color specification in XcmsTekHVC for the maximum Chroma, the Value at which that maximum Chroma is reached and actual Hue (MaxVC) or minimum Value and the actual Hue and Chroma (MinL) at which the maximum Chroma (MaxC and MaxVC), maximum Value (MaxV), or minimum Value (MinL) was found. The white point associated with the returned color specification is the Screen White Point. The value returned in the pixel member is undefined.</dd> 
<dt><i>hue</i></dt> 
<dd>Specifies the Hue in which to find the maximum Chroma (MaxC and MaxVC), maximum Value (MaxV), the maximum Chroma/Value samples (MaxVSamples), or the minimum Value (MinL).</dd> 
<dt><i>nsamples</i></dt> 
<dd>Specifies the number of samples.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the Value in which to find the maximum Chroma (MaxC) or minimum Value (MinL).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsTekHVCQueryMaxC</b> function, given a Hue and Value, determines the maximum Chroma in TekHVC color space displayable by the screen. It returns the maximum Chroma along with the actual Hue and Value at which the maximum Chroma was found.</p>
<p>The <b>XcmsTekHVCQueryMaxV</b> function, given a Hue and Chroma, determines the maximum Value in TekHVC color space displayable by the screen. It returns the maximum Value and the actual Hue and Chroma at which the maximum Value was found.</p>
<p>The <b>XcmsTekHVCQueryMaxVC</b> function, given a Hue, determines the maximum Chroma in TekHVC color space displayable by the screen and the Value at which that maximum Chroma is reached. It returns the maximum Chroma, the Value at which that maximum Chroma is reached, and the actual Hue for which the maximum Chroma was found.</p>
<p>The <b>XcmsTekHVCQueryMaxVSamples</b> returns nsamples of maximum Value, the Chroma at which that maximum Value is reached, and the actual Hue for which the maximum Chroma was found. These sample points may then be used to plot the maximum Value/Chroma boundary of the screen's color gamut for the specified Hue in TekHVC color space.</p>
<p>The <b>XcmsTekHVCQueryMinV</b> function, given a Hue and Chroma, determines the minimum Value in TekHVC color space displayable by the screen. It returns the minimum Value and the actual Hue and Chroma at which the minimum Value was found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcmscielabquerymaxc/">XcmsCIELabQueryMaxC</a></b>(3), <b><a href="/docs/linux/man/3-xcmscieluvquerymaxc/">XcmsCIELuvQueryMaxC</a></b>(3), <b><a href="/docs/linux/man/3-xcmsqueryblack/">XcmsQueryBlack</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

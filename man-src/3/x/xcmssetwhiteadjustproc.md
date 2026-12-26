---
title: "xcmssetwhiteadjustproc(3)"
name: "xcmssetwhiteadjustproc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcmssetwhiteadjustproc/"
description: "XcmsSetWhitePoint, XcmsSetWhiteAdjustProc – modifying CCC attributes"
---

<p>XcmsSetWhitePoint, XcmsSetWhiteAdjustProc – modifying CCC attributes</p> <h2>SYNTAX</h2>
<p>Status XcmsSetWhitePoint(XcmsCCC <i>ccc</i>, XcmsColor *<i>color</i>);</p>
<p>XcmsWhiteAdjustProc XcmsSetWhiteAdjustProc(XcmsCCC <i>ccc</i>, XcmsWhiteAdjustProc <i>white_adjust_proc</i>, XPointer <i>client_data</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ccc</i></dt> 
<dd>Specifies the CCC.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies client data for the white point adjustment procedure or NULL.</dd> 
<dt><i>color</i></dt> 
<dd>Specifies the new Client White Point.</dd> 
<dt><i>white_adjust_proc</i></dt> 
<dd>Specifies the white point adjustment procedure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XcmsSetWhitePoint</b> function changes the Client White Point in the specified CCC. Note that the pixel member is ignored and that the color specification is left unchanged upon return. The format for the new white point must be <b>XcmsCIEXYZFormat</b>, <b>XcmsCIEuvYFormat</b>, <b>XcmsCIExyYFormat</b>, or <b>XcmsUndefinedFormat</b>. If the color argument is NULL, this function sets the format component of the Client White Point specification to <b>XcmsUndefinedFormat</b>, indicating that the Client White Point is assumed to be the same as the Screen White Point.</p>
<p>This function returns nonzero status if the format for the new white point is valid; otherwise, it returns zero.</p>

<p>The <b>XcmsSetWhiteAdjustProc</b> function first sets the white point adjustment procedure and client data in the specified CCC with the newly specified procedure and client data and then returns the old procedure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-displayofccc/">DisplayOfCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmscccofcolormap/">XcmsCCCOfColormap</a></b>(3), <b><a href="/docs/linux/man/3-xcmsconvertcolors/">XcmsConvertColors</a></b>(3), <b><a href="/docs/linux/man/3-xcmscreateccc/">XcmsCreateCCC</a></b>(3), <b><a href="/docs/linux/man/3-xcmsdefaultccc/">XcmsDefaultCCC</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>

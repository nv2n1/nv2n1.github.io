---
title: "pl_setcontlabelparam(3)"
name: "pl_setcontlabelparam"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pl_setcontlabelparam/"
description: "pl_setcontlabelparam – Set parameters of contour labelling other than format of numerical label"
---

<p><b>pl_setcontlabelparam</b> - Set parameters of contour labelling other than format of numerical label</p> <h2>SYNOPSIS</h2>
<pre><code>pl_setcontlabelparam(offset, size, spacing, active)</code></pre><h2>DESCRIPTION</h2>
<p>Set parameters of contour labelling other than those handled by <b>pl_setcontlabelformat</b>(3plplot).</p>
<p>Redacted form: <b>pl_setcontlabelparam(offset, size, spacing, active)</b></p>
<p>This function is used in example 9.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>offset</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Offset of label from contour line (if set to 0.0, labels are printed on the lines). Default value is 0.006.</dd> 
<dt><i>size</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Font height for contour labels (normalized). Default value is 0.3.</dd> 
<dt><i>spacing</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Spacing parameter for contour labels. Default value is 0.1.</dd> 
<dt><i>active</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Activate labels. Set to 1 if you want contour labels on. Default is off (0).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

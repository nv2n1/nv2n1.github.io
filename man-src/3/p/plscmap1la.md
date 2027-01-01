---
title: "plscmap1la(3)"
name: "plscmap1la"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plscmap1la/"
description: "plscmap1la – Set cmap1 colors and alpha transparency using a piece-wise linear relationship"
---

<p><b>plscmap1la</b> - Set cmap1 colors and alpha transparency using a piece-wise linear relationship</p> <h2>SYNOPSIS</h2>
<pre><code>plscmap1la(itype, npts, intensity, coord1, coord2, coord3, alpha, alt_hue_path)</code></pre><h2>DESCRIPTION</h2>
<p>This is a variant of <b>plscmap1l</b>(3plplot) that supports alpha channel transparency. It sets cmap1 colors using a piece-wise linear relationship between cmap1 intensity index (0.0-1.0) and position in HLS or RGB color space (see the PLplot documentation) with <i>alpha</i> transparency value (0.0-1.0). It may be called at any time.</p>
<p>Redacted form: <b>plscmap1la(itype, intensity, coord1, coord2, coord3, alpha, alt_hue_path) </b></p>
<p>This function is used in example 30.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>itype</i> (<b>PLBOOL</b>(3plplot), input)</dt> 
<dd>true: RGB, false: HLS.</dd> 
<dt><i>npts</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>number of control points.</dd> 
<dt><i>intensity</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the cmap1 intensity index (0.0-1.0) in ascending order for each control point.</dd> 
<dt><i>coord1</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the first coordinate (H or R) for each control point.</dd> 
<dt><i>coord2</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the second coordinate (L or G) for each control point.</dd> 
<dt><i>coord3</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the third coordinate (S or B) for each control point.</dd> 
<dt><i>alpha</i> (<b>PLFLT_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector containing the alpha transparency value (0.0-1.0) for each control point.</dd> 
<dt><i>alt_hue_path</i> (<b>PLBOOL_VECTOR</b>(3plplot), input)</dt> 
<dd>A vector (with <i>npts - 1</i> elements) containing the alternative interpolation method Boolean value for each control point interval. (alt_hue_path[i] refers to the interpolation interval between the i and i + 1 control points).  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

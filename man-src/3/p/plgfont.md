---
title: "plgfont(3)"
name: "plgfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plgfont/"
description: "plgfont – Get family, style and weight of the current font"
---

<p><b>plgfont</b> - Get family, style and weight of the current font</p> <h2>SYNOPSIS</h2>
<pre><code>plgfont(p_family, p_style, p_weight)</code></pre><h2>DESCRIPTION</h2>
<p>Gets information about current font. See the PLplot documentation for more information on font selection.</p>
<p>Redacted form: <b>plgfont(p_family, p_style, p_weight)</b></p>
<p>This function is used in example 23.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>p_family</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the current font family. The available values are given by the PL_FCI_* constants in plplot.h. Current options are PL_FCI_SANS, PL_FCI_SERIF, PL_FCI_MONO, PL_FCI_SCRIPT and PL_FCI_SYMBOL. If p_family is NULL then the font family is not returned.</dd> 
<dt><i>p_style</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the current font style. The available values are given by the PL_FCI_* constants in plplot.h. Current options are PL_FCI_UPRIGHT, PL_FCI_ITALIC and PL_FCI_OBLIQUE. If p_style is NULL then the font style is not returned.</dd> 
<dt><i>p_weight</i> (<b>PLINT_NC_SCALAR</b>(3plplot), output)</dt> 
<dd>Returned value of the current font weight. The available values are given by the PL_FCI_* constants in plplot.h. Current options are PL_FCI_MEDIUM and PL_FCI_BOLD. If p_weight is NULL then the font weight is not returned.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

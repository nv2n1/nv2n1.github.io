---
title: "plsfont(3)"
name: "plsfont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsfont/"
description: "plsfont – Set family, style and weight of the current font"
---

<p><b>plsfont</b> - Set family, style and weight of the current font</p> <h2>SYNOPSIS</h2>
<pre><code>plsfont(family, style, weight)</code></pre><h2>DESCRIPTION</h2>
<p>Sets the current font. See the PLplot documentation for more information on font selection.</p>
<p>Redacted form: <b>plsfont(family, style, weight)</b></p>
<p>This function is used in example 23.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>family</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Font family to select for the current font. The available values are given by the PL_FCI_* constants in plplot.h. Current options are PL_FCI_SANS, PL_FCI_SERIF, PL_FCI_MONO, PL_FCI_SCRIPT and PL_FCI_SYMBOL. A negative value signifies that the font family should not be altered.</dd> 
<dt><i>style</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Font style to select for the current font. The available values are given by the PL_FCI_* constants in plplot.h. Current options are PL_FCI_UPRIGHT, PL_FCI_ITALIC and PL_FCI_OBLIQUE. A negative value signifies that the font style should not be altered.</dd> 
<dt><i>weight</i> (<b>PLINT</b>(3plplot), input)</dt> 
<dd>Font weight to select for the current font. The available values are given by the PL_FCI_* constants in plplot.h. Current options are PL_FCI_MEDIUM and PL_FCI_BOLD. A negative value signifies that the font weight should not be altered.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

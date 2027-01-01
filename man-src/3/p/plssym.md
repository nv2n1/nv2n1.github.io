---
title: "plssym(3)"
name: "plssym"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plssym/"
description: "plssym – Set symbol size"
---

<p><b>plssym</b> - Set symbol size</p> <h2>SYNOPSIS</h2>
<pre><code>plssym(def, scale)</code></pre><h2>DESCRIPTION</h2>
<p>This sets up the size of all subsequent symbols drawn by <b>plpoin</b>(3plplot) and <b>plsym</b>(3plplot). The actual height of a symbol is the product of the default symbol size and a scaling factor as for the character height.</p>
<p>Redacted form: <b>plssym(def, scale)</b></p>
<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>def</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The default height of a symbol in millimeters, should be set to zero if the default height is to remain unchanged.</dd> 
<dt><i>scale</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Scale factor to be applied to default to get actual symbol height.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

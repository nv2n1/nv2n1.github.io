---
title: "plsmin(3)"
name: "plsmin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsmin/"
description: "plsmin – Set length of minor ticks"
---

<p><b>plsmin</b> - Set length of minor ticks</p> <h2>SYNOPSIS</h2>
<pre><code>plsmin(def, scale)</code></pre><h2>DESCRIPTION</h2>
<p>This sets up the length of the minor ticks and the length of the terminals on error bars. The actual length is the product of the default length and a scaling factor as for character height.</p>
<p>Redacted form: <b>plsmin(def, scale)</b></p>
<p>This function is used in example 29.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>def</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The default length of a minor tick in millimeters, should be set to zero if the default length is to remain unchanged.</dd> 
<dt><i>scale</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Scale factor to be applied to default to get actual tick length.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

---
title: "plsdidev(3)"
name: "plsdidev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsdidev/"
description: "plsdidev – Set parameters that define current device-space window"
---

<p><b>plsdidev</b> - Set parameters that define current device-space window</p> <h2>SYNOPSIS</h2>
<pre><code>plsdidev(mar, aspect, jx, jy)</code></pre><h2>DESCRIPTION</h2>
<p>Set relative margin width, aspect ratio, and relative justification that define current device-space window. If you want to just use the previous value for any of these, just pass in the magic value PL_NOTSET. It is unlikely that one should ever need to change the aspect ratio but it's in there for completeness. If <b>plsdidev</b>(3plplot) is not called the default values of <i>mar</i>, <i>jx</i>, and <i>jy</i> are all 0. <i>aspect</i> is set to a device-specific value.</p>
<p>Redacted form: <b>plsdidev(mar, aspect, jx, jy)</b></p>
<p>This function is used in example 31.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mar</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative margin width.</dd> 
<dt><i>aspect</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Aspect ratio.</dd> 
<dt><i>jx</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative justification in x. Value must lie in the range -0.5 to 0.5.</dd> 
<dt><i>jy</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>Relative justification in y. Value must lie in the range -0.5 to 0.5.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

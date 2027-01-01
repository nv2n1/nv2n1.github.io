---
title: "plsvpa(3)"
name: "plsvpa"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plsvpa/"
description: "plsvpa – Specify viewport in absolute coordinates"
---

<p><b>plsvpa</b> - Specify viewport in absolute coordinates</p> <h2>SYNOPSIS</h2>
<pre><code>plsvpa(xmin, xmax, ymin, ymax)</code></pre><h2>DESCRIPTION</h2>
<p>Alternate routine to <b>plvpor</b>(3plplot) for setting up the viewport. This routine should be used only if the viewport is required to have a definite size in millimeters. The routine <b>plgspa</b>(3plplot) is useful for finding out the size of the current subpage.</p>
<p>Redacted form: <b>plsvpa(xmin, xmax, ymin, ymax)</b></p>
<p>This function is used in example 10.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>xmin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The distance of the left-hand edge of the viewport from the left-hand edge of the subpage in millimeters.</dd> 
<dt><i>xmax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The distance of the right-hand edge of the viewport from the left-hand edge of the subpage in millimeters.</dd> 
<dt><i>ymin</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The distance of the bottom edge of the viewport from the bottom edge of the subpage in millimeters.</dd> 
<dt><i>ymax</i> (<b>PLFLT</b>(3plplot), input)</dt> 
<dd>The distance of the top edge of the viewport from the bottom edge of the subpage in millimeters.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

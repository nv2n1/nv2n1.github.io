---
title: "plstransform(3)"
name: "plstransform"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plstransform/"
description: "plstransform – Set a global coordinate transform function"
---

<p><b>plstransform</b> - Set a global coordinate transform function</p> <h2>SYNOPSIS</h2>
<pre><code>plstransform(coordinate_transform, coordinate_transform_data)</code></pre><h2>DESCRIPTION</h2>
<p>This function can be used to define a coordinate transformation which affects all elements drawn within the current plot window. The <i>coordinate_transform</i> callback function is similar to that provided for the <b>plmap</b>(3plplot) and <b>plmeridians</b>(3plplot) functions. The <i>coordinate_transform_data</i> parameter may be used to pass extra data to <i>coordinate_transform</i>.</p>
<p>Redacted form: General: <b>plstransform(coordinate_transform, coordinate_transform_data)</b></p>

<p>This function is used in examples 19 and 22.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>coordinate_transform</i> (<b>PLTRANSFORM_callback</b>(3plplot), input)</dt> 
<dd>A callback function that defines the transformation from the input (x, y) world coordinates to new PLplot world coordinates. If <i>coordinate_transform</i> is not supplied (e.g., is set to NULL in the C case), then no transform is applied.</dd> 
<dt><i>coordinate_transform_data</i> (<b>PLPointer</b>(3plplot), input)</dt> 
<dd>Optional extra data for <i>coordinate_transform</i>.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

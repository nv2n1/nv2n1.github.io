---
title: "upscale_perm(1)"
name: "upscale_perm"
section: "1"
letter: "u"
url: "/docs/linux/man/1-upscale_perm/"
description: "upscale_perm – Upscale permeability"
---

<p>upscale_perm – Upscale permeability</p> <h2>SYNOPSIS</h2>
<pre><code>upscale_perm [option value] [grid file]</code></pre><h2>DESCRIPTION</h2>
<p>Upscale permeability to one effective permeability tensor for the whole model.</p>
<p>Example usage:</p>
<p>upscale_perm -bc p -output upscaledperm.txt grid.grdecl</p> <h2>OPTIONS</h2>
<p><b>-bc</b> Which boundary conditions to use. Possible values are p (periodic), f (fixed) or l (linear). Defaults to f. <b>-output</b> Filename for where to write upscaled values.</p> <h2>REPORTING BUGS</h2>
<p>Report on github repository &lt;https://github.com/OPM/opm-upscaling/issues&gt;</p> <h2>SEE ALSO</h2>
<p>upscale_perm</p>

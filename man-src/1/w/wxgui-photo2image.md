---
title: "wxGUI.photo2image(1)"
name: "wxgui-photo2image"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxgui-photo2image/"
description: "This module is based on g.gui.gcp, the GCP manager of GRASS. It is part of i.ortho.photo suite."
---

<p>This module is based on <b>g.gui.gcp</b>, the GCP manager of GRASS. It is part of i.ortho.photo suite.</p>
<p>The aim of this module is to give absolute location values to the fiducial points present (in number of 4 or 8) in a <i>scanned</i> aerial photo.</p>
<p>This is necessary as (manual) scanning introduces distortions, rotations and also may not be limited to scan the boundary of the photo itself. It is thus necessary to give to each fiducial the exact coordinates in mm as given by the aerial photographic instrument design, which is unique per camera.</p>
<p>This module requires you to have made a group with your aerial photo <b>(i.group)</b>, a camera description file <b>(i.ortho.target)</b> and use them to launch the module. Additional requirements are the order of rectification (1 if no of Fiducials is 4, 2 if no of Fiducials is 8) and an extension file (if not given, defaults to \$filename_ip2i_out)</p>
<p>An example for project <b>imagery60</b>: <br/>
</p>
<pre>g.gui.photo2image group=aerial@PERMANENT raster=gs13.1@PERMANENT camera=gscamera order=2 extension=try --o
</pre> <h3>Screenshot of g.gui.photo2image</h3>
<p><i>Figure: Screenshot of g.gui.photo2image</i></p> <h2>For a detailed operation manual please read</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p>
<p>See also video tutorials on GRASS Wiki.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.ortho.photo,</i> <i>i.group,</i> <i>i.ortho.camera,</i> <i>i.ortho.target,</i> <i>i.rectify,</i> <i>m.transform,</i> <i>v.rectify</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Metz <br/> <i>Based on the Georectifier (GRASS 6.4.0)</i> by Michael Barton <br/> Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI GCP Manager for photo to image registration source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:22 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

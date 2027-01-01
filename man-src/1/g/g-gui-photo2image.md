---
title: "g.gui.photo2image(1)"
name: "g-gui-photo2image"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-photo2image/"
description: "g.gui.photo2image – Corrects scanning distortions of a paper photo."
---

<p><i></i><b>g.gui.photo2image</b> - Corrects scanning distortions of a paper photo.</p> <h2>KEYWORDS</h2>
<p>imagery, GUI, aerial, photo, georectification, geometry, GCP</p> <h2>SYNOPSIS</h2>
<p>g.gui.photo2image g.gui.photo2image --help g.gui.photo2image group=name raster=name camera=string order=string extension=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input imagery group</dd> 
<dt><b>raster</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>camera</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The name of the camera (generated in i.ortho.camera) <br/> The name of the camera (generated in i.ortho.camera)</dd> 
<dt><b>order</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The rectification order (no of Fiducial=4 -&gt; order=1, no of Fiducial=8 -&gt; order=2) <br/> The rectification order (no of Fiducial=4 -&gt; order=1, no of Fiducial=8 -&gt; order=2) <br/> Default: <i>1</i></dd> 
<dt><b>extension</b>=<i>string</i> <b>[required]</b></dt> 
<dd>The name of the output files extension (used in i.rectify) <br/> The name of the output files extension (used in i.rectify) <br/> Default: <i>_ip2i_out</i></dd>
</dl><h2>DESCRIPTION</h2>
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

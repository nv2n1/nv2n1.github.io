---
title: "d.labels(1)"
name: "d-labels"
section: "1"
letter: "d"
url: "/docs/linux/man/1-d-labels/"
description: "d.labels – Displays text labels (created with v.label) to the active frame on the graphics monitor."
---

<p><i></i><b>d.labels</b> - Displays text labels (created with v.label) to the active frame on the graphics monitor.</p> <h2>KEYWORDS</h2>
<p>display, paint labels</p> <h2>SYNOPSIS</h2>
<p>d.labels d.labels --help d.labels [-i] labels=string [minreg=float] [maxreg=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Ignore rotation setting and draw horizontally</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>labels</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of label file</dd> 
<dt><b>minreg</b>=<i>float</i></dt> 
<dd>Minimum region size (diagonal) when labels are displayed</dd> 
<dt><b>maxreg</b>=<i>float</i></dt> 
<dd>Maximum region size (diagonal) when labels are displayed</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>d.labels</i> displays a <i>paint</i> label file in the active display frame on the graphics monitor. Each label has components which determine the text, the location of the text on the image, its size, and the background for the text. This file can be generated with the <i>v.label</i> program or simply created by the user as an ASCII file (using a text editor) and placed in the appropriate directory under the user’s current mapset and project (i.e. $MAPSET/paint/labels/).</p> <h2>NOTES</h2>
<p>Some of the information stored in the label file is unused by <i>d.labels</i>. This extra information is used by such programs as <i>ps.map</i>.</p>
<p>This module was formerly known as <i>d.paint.labels</i>. The old version of <i>d.labels</i> from GRASS 5, which provided interactive placement and modification of paint labels, still needs to have its functionality merged into this module.</p> <h2>SEE ALSO</h2>
<p><i>d.font</i> <br/> <i>d.text</i> <br/> <i>d.title</i> <br/> <i>ps.map</i> <br/> <i>v.label</i></p> <h2>AUTHOR</h2>
<p>James Westervelt, U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: d.labels source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Display index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

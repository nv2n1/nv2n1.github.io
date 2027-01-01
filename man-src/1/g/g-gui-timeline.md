---
title: "g.gui.timeline(1)"
name: "g-gui-timeline"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gui-timeline/"
description: "g.gui.timeline – Allows comparing temporal datasets by displaying their temporal extents in a plot."
---

<p><i></i><b>g.gui.timeline</b> - Allows comparing temporal datasets by displaying their temporal extents in a plot.</p> <h2>KEYWORDS</h2>
<p>general, GUI, temporal, plot</p> <h2>SYNOPSIS</h2>
<p>g.gui.timeline g.gui.timeline --help g.gui.timeline [-3] [inputs=name[,name,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-3</b></dt> 
<dd>Show also 3D plot of spatio-temporal extents</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>inputs</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of the input space time datasets</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>Timeline Tool</b> is a <i>wxGUI</i> component which allows the user to compare the extents of temporal datasets (strds, stvds, str3ds) in a plot.</p>
<p>Supported features:</p> <ul> <li>temporal datasets with interval/point and absolute/relative time</li> <li>2D plots - temporal extent</li> <li>3D plots - spatio-temporal extent (matplotlib &gt;= 1.0.0)</li> <li>pop-up annotations with basic metadata</li>
</ul> <h2>NOTES</h2>
<p><i>g.gui.timeline</i> requires the Python plotting library Matplotlib.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>Temporal data processing,</i> <i>wxGUI,</i> <i>wxGUI components</i> <i></i></p> <h2>AUTHOR</h2>
<p>Anna Kratochvilova, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Timeline Tool source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:56:22 2026</p>
<p>Main index | GUI index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

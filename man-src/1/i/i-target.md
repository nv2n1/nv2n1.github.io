---
title: "i.target(1)"
name: "i-target"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-target/"
description: "i.target – Targets an imagery group to a GRASS location and mapset."
---

<p><i></i><b>i.target</b> - Targets an imagery group to a GRASS location and mapset.</p> <h2>KEYWORDS</h2>
<p>imagery, map management</p> <h2>SYNOPSIS</h2>
<p>i.target i.target --help i.target [-c] group=name [location=string] [mapset=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Set current location and mapset as target for imagery group</dd> 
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
<dt><b>location</b>=<i>string</i></dt> 
<dd>Name of imagery target location</dd> 
<dt><b>mapset</b>=<i>string</i></dt> 
<dd>Name of target mapset</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.target</i> targets an imagery group to a GRASS data base project name and mapset. A project name and mapset are required for the <i>i.rectify</i> imagery module, into which to write the rectified map just prior to completion of the program; <i>i.target</i> enables the user to specify this project. <i>i.target</i> must be run before <i>g.gui.gcp</i> and <i>i.rectify</i>.</p> <h2>NOTES</h2>
<p>The module’s first option asks for the name of the imagery group that needs a target. The imagery group must be present in the user’s current mapset. An imagery group may be targeted to any GRASS project.</p>
<p>If a group name is given without setting options, the currently targeted group will be displayed.</p> <h2>SEE ALSO</h2>
<p>The GRASS 4 <i></i> <i>Image Processing manual</i></p>
<p><i></i> <i>g.gui.gcp,</i> <i>i.group,</i> <i>i.rectify</i> <i></i> <br/> <i></i> <i>Manage Ground Control Points</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory</p>
<p>Parser support: Bob Covill</p> <h2>SOURCE CODE</h2>
<p>Available at: i.target source code (history)</p>
<p>Latest change: Tuesday Oct 21 09:57:14 2025 in commit: fb0165c2d021b7700528aca09c224847be871729</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

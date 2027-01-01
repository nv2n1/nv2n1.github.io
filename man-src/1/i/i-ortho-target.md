---
title: "i.ortho.target(1)"
name: "i-ortho-target"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ortho-target/"
description: "i.ortho.target – Select or modify the imagery group target."
---

<p><i></i><b>i.ortho.target</b> - Select or modify the imagery group target.</p> <h2>KEYWORDS</h2>
<p>imagery, orthorectify</p> <h2>SYNOPSIS</h2>
<p>i.ortho.target i.ortho.target --help i.ortho.target group=name target_project=name target_mapset=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of imagery group for ortho-rectification</dd> 
<dt><b>target_project</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Project (location) name <br/> Name of target project (location) for ortho-rectification</dd> 
<dt><b>target_mapset</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of mapset (default: current search path) <br/> Name of target mapset for ortho-rectification</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.ortho.target</i> sets the image group target project (location) and mapset.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.ortho.photo,</i> <i>i.ortho.elev,</i> <i>i.ortho.camera,</i> <i>g.gui.photo2image,</i> <i>g.gui.image2target,</i> <i>i.ortho.init,</i> <i>i.ortho.rectify</i> <i></i></p> <h2>AUTHOR</h2>
<p>Mike Baba, DBA Systems, Inc. <br/> GRASS development team, 2017</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ortho.target source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

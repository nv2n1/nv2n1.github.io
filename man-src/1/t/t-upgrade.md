---
title: "t.upgrade(1)"
name: "t-upgrade"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-upgrade/"
description: "t.upgrade – Upgrades the version of the temporal database."
---

<p><i></i><b>t.upgrade</b> - Upgrades the version of the temporal database.</p> <h2>KEYWORDS</h2>
<p>temporal, metadata, time</p> <h2>SYNOPSIS</h2>
<p>t.upgrade t.upgrade --help t.upgrade [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>t.upgrade</i> module upgrades the temporal database in the current mapset from version 2 (default in GRASS 7) to 3 (default in GRASS 8). The version 3 introduces a semantic label support, see <i>i.band.library</i> for details.</p> <h2>EXAMPLE</h2>
<pre>t.upgrade
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.info</i> <i></i></p> <h2>AUTHORS</h2>
<p>Martin Landa and Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: t.upgrade source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

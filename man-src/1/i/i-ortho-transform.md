---
title: "i.ortho.transform(1)"
name: "i-ortho-transform"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ortho-transform/"
description: "i.ortho.transform – Computes a coordinate transformation based on the control points."
---

<p><i></i><b>i.ortho.transform</b> - Computes a coordinate transformation based on the control points.</p> <h2>KEYWORDS</h2>
<p>imagery, orthorectify, transformation, GCP</p> <h2>SYNOPSIS</h2>
<p>i.ortho.transform i.ortho.transform --help i.ortho.transform [-srxp] group=name [format=string[,string,...]] [coords=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Display summary information</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse transform of coords file or coeff. dump <br/> Target east,north,height coordinates to local x,y,z</dd> 
<dt><b>-x</b></dt> 
<dd>Display transform matrix coefficients</dd> 
<dt><b>-p</b></dt> 
<dd>Enable panorama camera correction</dd> 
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
<dt><b>format</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Output format <br/> Options: <i>idx, src, dst, fwd, rev, fxy, rxy, fd, rd</i> <br/> Default: <i>fd,rd</i> <br/> <b>idx</b>: point index <br/> <b>src</b>: source coordinates <br/> <b>dst</b>: destination coordinates <br/> <b>fwd</b>: forward coordinates (destination) <br/> <b>rev</b>: reverse coordinates (source) <br/> <b>fxy</b>: forward coordinates difference (destination) <br/> <b>rxy</b>: reverse coordinates difference (source) <br/> <b>fd</b>: forward error (destination) <br/> <b>rd</b>: reverse error (source)</dd> 
<dt><b>coords</b>=<i>name</i></dt> 
<dd>File containing coordinates to transform (&quot;-&quot; to read from stdin) <br/> Local x,y,z coordinates to target east,north,height</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.ortho.transform</i> is an utility to compute transformation based upon GCPs and output error measurements.</p>
<p>If coordinates are given with the <b>input</b> file option or fed from stdin, both the input and the output format is &quot;x y z&quot; with one coordinate pair per line. Reverse transform is performed with the <b>-r</b> flag.</p>
<p>The <b>format</b> option determines how control points are printed out. A summary on the control points can be printed with the <b>-s</b> flag. The summary includes maximum deviation observed when transforming GCPs and overall RMS. The <b>format</b> option is ignored when coordinates are given with the <b>input</b> file option.</p> <h2>NOTES</h2>
<p>Ortho-transformation is a 2-step transformation. First, source coordinates are transformed to sensor coordinates, then sensor coordinates are transformed to target coordinates.</p> <h2>SEE ALSO</h2>
<p><i>i.rectify</i></p> <h2>TODO</h2>
<p>Update this document with x,y,z&lt;-&gt;E,N,H information</p> <h2>AUTHORS</h2>
<p>Brian J. Buckley <br/> Glynn Clements <br/> Hamish Bowman</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ortho.transform source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

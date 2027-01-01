---
title: "m.transform(1)"
name: "m-transform"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m-transform/"
description: "m.transform – Computes a coordinate transformation based on the control points."
---

<p><i></i><b>m.transform</b> - Computes a coordinate transformation based on the control points.</p> <h2>KEYWORDS</h2>
<p>miscellaneous, transformation, GCP</p> <h2>SYNOPSIS</h2>
<p>m.transform m.transform --help m.transform [-srx] group=name order=integer [format=string[,string,...]] [input=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Display summary information</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse transform of coords file or coeff. dump <br/> Target east,north coordinates to local x,y</dd> 
<dt><b>-x</b></dt> 
<dd>Display transform matrix coefficients</dd> 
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
<dt><b>order</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Rectification polynomial order <br/> Options: <i>1-3</i> <br/> Default: <i>1</i></dd> 
<dt><b>format</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Output format <br/> Options: <i>idx, src, dst, fwd, rev, fxy, rxy, fd, rd</i> <br/> Default: <i>fd,rd</i> <br/> <b>idx</b>: point index <br/> <b>src</b>: source coordinates <br/> <b>dst</b>: destination coordinates <br/> <b>fwd</b>: forward coordinates (destination) <br/> <b>rev</b>: reverse coordinates (source) <br/> <b>fxy</b>: forward coordinates difference (destination) <br/> <b>rxy</b>: reverse coordinates difference (source) <br/> <b>fd</b>: forward error (destination) <br/> <b>rd</b>: reverse error (source)</dd> 
<dt><b>input</b>=<i>name</i></dt> 
<dd>File containing coordinates to transform (&quot;-&quot; to read from stdin) <br/> Local x,y coordinates to target east,north</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>m.transform</i> is an utility to compute transformation based upon GCPs and output error measurements.</p>
<p>If coordinates are given with the <b>input</b> file option or fed from stdin, both the input and the output format is &quot;x y&quot; with one coordinate pair per line. Reverse transform is performed with the <b>-r</b> flag.</p>
<p>The <b>format</b> option determines how control points are printed out. A summary on the control points can be printed with the <b>-s</b> flag. The summary includes maximum deviation observed when transforming GCPs and overall RMS. The <b>format</b> option is ignored when coordinates are given with the <b>input</b> file option.</p> <h2>NOTES</h2>
<p>The transformations are:</p>
<p>order=1: <br/>
</p>
<pre>    e = [E0 E1][1]·[1]
        [E2  0][e] [n]
    n = [N0 N1][1]·[1]
        [N2  0][e] [n]
</pre><p>order=2:
</p><pre>    e = [E0 E1 E3][1 ] [1 ]
        [E2 E4  0][e ]·[n ]
        [E5  0  0][e²] [n²]
    n = [N0 N1 N3][1 ] [1 ]
        [N2 N4  0][e ]·[n ]
        [N5  0  0][e²] [n²]
</pre><p>order=3:
</p><pre>    e = [E0 E1 E3 E6][1 ] [1 ]
        [E2 E4 E7  0][e ]·[n ]
        [E5 E8  0  0][e²] [n²]
        [E9  0  0  0][e³] [n³]
    n = [N0 N1 N3 N6][1 ] [1 ]
        [N2 N4 N7  0][e ]·[n ]
        [N5 N8  0  0][e²] [n²]
        [N9  0  0  0][e³] [n³]
</pre><p>[&quot;·&quot; = dot-product, (AE)·N = N’EA]</p><p>In other words, <i>order=1</i> and <i>order=2</i> are equivalent to <i>order=3</i> with the higher coefficients equal to zero.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.ortho.transform,</i> <i>i.rectify,</i> <i>v.rectify,</i> <i>v.transform</i> <i></i></p> <h2>AUTHORS</h2>
<p>Brian J. Buckley <br/> Glynn Clements <br/> Hamish Bowman</p> <h2>SOURCE CODE</h2>
<p>Available at: m.transform source code (history)</p>
<p>Latest change: Thursday Jul 24 04:25:59 2025 in commit: 7882012b70873fbd1db9a7b3fe0a8e5175f477f5</p>
<p>Main index | Miscellaneous index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

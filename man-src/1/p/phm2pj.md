---
title: "phm2pj(1)"
name: "phm2pj"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phm2pj/"
description: "phm2pj – calculate projections through a phantom object."
---

<p>phm2pj – calculate projections through a phantom object.</p>
 <h2>SYNOPSIS</h2>
<pre><code>phm2pj outfile ndet nview [--phantom phantom-name] [--phmfile filename] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><i>phm2pj</i> calculates projections through a phantom object, either a predefined --phantom or a --phmfile.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--outfile</b></dt> 
<dd>Name of output file for projections</dd> 
<dt><b>--ndet</b></dt> 
<dd>Number of detectors  </dd> 
<dt><b>--nview</b></dt> 
<dd>Number of rotated views  </dd> 
<dt><b>--phantom</b></dt> 
<dd>Predefined phantom to use for projection: can be one of</dd>
</dl> <dl> 
<dt><b>herman</b></dt> 
<dd>Herman head phantom</dd> 
<dt><b>herman-b</b></dt> 
<dd>Herman head phantom (Bordered)</dd> 
<dt><b>shepp-logan</b></dt> 
<dd>Shepp-Logan head phantom</dd> 
<dt><b>shepp-logan-b</b></dt> 
<dd>Shepp-Logan head phantom (Bordered)</dd> 
<dt><b>unitpulse</b></dt> 
<dd>Unit pulse phantom</dd>
</dl> <dl> 
<dt><b>--phmfile <i>name</i></b></dt> 
<dd>Get Phantom from phantom file</dd> 
<dt><b>--desc</b></dt> 
<dd>Description of raysum</dd> 
<dt><b>--nray</b></dt> 
<dd>Number of rays per detector (default = 1)</dd> 
<dt><b>--rotangle</b></dt> 
<dd>Degrees to rotate view through (multiple of PI) (default = 1)</dd> 
<dt><b>--geometry</b></dt> 
<dd>Geometry of scanning</dd>
</dl> <dl> 
<dt><b>parallel</b></dt> 
<dd>Parallel scan beams (default)</dd> 
<dt><b>equilinear</b></dt> 
<dd>Equilinear divergent scan beams</dd> 
<dt><b>equiangular</b></dt> 
<dd>Equiangular divergent scan beams</dd>
</dl> <dl> 
<dt><b>--focal-length</b></dt> 
<dd>Focal length ratio (ratio to radius of phantom) (default = 1)</dd> 
<dt><b>--field-of-view</b></dt> 
<dd>Field of view (ratio to diameter of phantom square) (default = 1)</dd> 
<dt><b>--trace</b></dt> 
<dd>Trace level to use, one of:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No tracing (default)</dd> 
<dt><b>console</b></dt> 
<dd>Trace text level</dd>
</dl> <dl> 
<dt><b>--verbose</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>--debug</b></dt> 
<dd>Debug mode</dd> 
<dt><b>--version</b></dt> 
<dd>Print version</dd> 
<dt><b>--help</b></dt> 
<dd>Print a terse help message</dd>
</dl> <h2>AUTHORS</h2>
<p>Kevin Rosenberg, M.D. &lt;kevin@ctsim.org&gt;</p> <h2>HISTORY</h2>
<p>CTSim was begun in 1983 using MS-DOS and an EGA display adapter. In 1999 it was ported to GNU/Linux and later ported to Microsoft Windows.</p> <h2>SEE ALSO</h2>
<p><b>ctsim</b>(1) <b>ctsimtext</b>(1) <b>if1</b>(1) <b>if2</b>(1) <b>ifinfo</b>(1) <b>linogram</b>(1) <b>phm2helix</b>(1) <b>phm2if</b>(1) <b>pj2if</b>(1) <b>pjHinterp</b>(1) <b>pjinfo</b>(1) <b>pjrec</b>(1)</p>

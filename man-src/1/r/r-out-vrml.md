---
title: "r.out.vrml(1)"
name: "r-out-vrml"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-vrml/"
description: "r.out.vrml – Exports a raster map to the Virtual Reality Modeling Language (VRML)."
---

<p><i></i><b>r.out.vrml</b> - Exports a raster map to the Virtual Reality Modeling Language (VRML).</p> <h2>KEYWORDS</h2>
<p>raster, export, output, VRML</p> <h2>SYNOPSIS</h2>
<p>r.out.vrml r.out.vrml --help r.out.vrml elevation=name [color=name] [exaggeration=float] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>elevation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>color</b>=<i>name</i></dt> 
<dd>Name of input color map</dd> 
<dt><b>exaggeration</b>=<i>float</i></dt> 
<dd>Vertical exaggeration <br/> Default: <i>1.0</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output VRML file</dd>
</dl><h2>DESCRIPTION</h2>
<p>This module exports a GRASS raster map to the Virtual Reality Modeling Language (VRML) format for 3D visualization.</p>
<p>This version only outputs raster maps in VRML 1.0 format. The newer VRML 2.0 format will be more efficient for geographic applications, as it introduces an &quot;ElevationGrid&quot; node so that only the elevation points will have to be written instead of the whole geometry. The vast majority of VRML viewers currently only support VRML 1.0. If the extension &quot;wrl&quot; (world) is not present in the he <i>output</i> parameter, it will be added.</p> <h2>WARNING</h2>
<p>VRML is not well suited for large geometries which can result from even a small geographic region. Most viewers seem to bog down with more than 12,000 polygons, depending on your hardware &amp; specific viewer. Each grid cell results in two polygons, so a reasonable size region would be something less than about 75x75. For improved performance and smaller file size, leave off a color map. Since VRML is ascii text, gzip works very well to significantly compress file size.</p> <h2>NOTES</h2>
<p>This is a preliminary release of &quot;<i>r.out.vrml</i>&quot;. For further information about VRML and available viewers for various platforms, see:</p>
<p>VRML Virtual Reality Modeling Language</p> <h2>BUGS</h2>
<p>Currently the region is transformed to a unit size, so real geographic location is lost. Side effects when working in a lat-lon project are that besides general distortion due to projection, a very small exaggeration factor (on order of .001) must be used to compensate for vertical units expected to be the same as map units.</p> <h2>TODO</h2>
<p>Update to the more modern GeoVRML format, or probably better the next generation X3D format. See also the Xj3D project.</p>
<p>Future plans for this module are to allow draping of sites objects and vector maps and using the new sites format available in floating point GRASS to embed WWW links into site objects. It will also be upgraded to support VRML 2.0 and will allow entering multiple preset &quot;views&quot; using the existing GRASS 3d_view file format.</p>
<p>Other possible additions:</p> <ul> <li>Allow animation of elevation, color, or sites based on user interaction.</li> <li>Degradation of the raster to produce TINs for improved performance.</li>
</ul> <h2>AUTHOR</h2>
<p>Bill Brown, US Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.vrml source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

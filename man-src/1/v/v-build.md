---
title: "v.build(1)"
name: "v-build"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-build/"
description: "v.build – Creates topology for vector map. Optionally also checks for topological errors."
---

<p><i></i><b>v.build</b> - Creates topology for vector map. <br/> Optionally also checks for topological errors.</p> <h2>KEYWORDS</h2>
<p>vector, topology, geometry</p> <h2>SYNOPSIS</h2>
<p>v.build v.build --help v.build [-e] map=name [error=name] option=string[,string,...] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-e</b></dt> 
<dd>Extensive checks for topological errors <br/> Perform in-depth checks for topological errors when building topology</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map</dd> 
<dt><b>error</b>=<i>name</i></dt> 
<dd>Name for output vector map where erroneous vector features are written to</dd> 
<dt><b>option</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Build topology or dump topology or indices to standard output <br/> Options: <i>build, dump, sdump, cdump, fdump</i> <br/> Default: <i>build</i> <br/> <b>build</b>: build topology <br/> <b>dump</b>: write topology to stdout <br/> <b>sdump</b>: write spatial index to stdout <br/> <b>cdump</b>: write category index to stdout <br/> <b>fdump</b>: write feature index to stdout (OGR simple-feature-based formats only)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.build</i> builds support files for GRASS vector maps. These support files supply topology and category information including spatial index that are needed by other GRASS modules.</p>
<p>GRASS is generating these support files automatically, only in rare cases the user has to (re)build them.</p>
<p>Refer to vector data processing in GRASS for more information on GRASS vector data model.</p> <h2>NOTES</h2>
<p><i>v.build</i> creates support files only for vector maps located in the user’s current mapset. It’s not possible to rebuild support files (<b>option=build</b>) for vector maps from other mapsets.</p>
<p>In case of errors, the user can optionally generate an <b>error</b> vector map containing the erroneous vectors for later inspection.</p>
<p>If <b>error</b> vector map is specified, <i>v.build</i> checks:</p> <ul> <li>isolated boundaries (which are not forming any areas),</li> <li>centroids outside of area,</li> <li>duplicated centroids.</li>
</ul> <p>Extensive checks for topological errors (flag <b>-e</b>) also includes:</p> <ul> <li>lines or boundaries of zero length,</li> <li>intersecting boundaries, i.e. overlapping areas,</li> <li>areas without centroids that are not isles.</li>
</ul> <h2>EXAMPLES</h2> <h3>Build topology</h3>
<p>Note that <b>option=build</b> also recreates spatial and category indices, not only topology. For linked OGR layers (see <i>v.external</i>) also feature index is created. <br/>
</p>
<pre>v.build map=urbanarea option=build
</pre>
<p>Note that the vector map <i>urbanarea</i> must be located in the current mapset.</p> <h3>Dump topology or indices</h3>
<p>Dump options print topology, spatial, category or feature index to standard output. Such information can also be printed for vector maps from other mapsets. A description of the vector topology is available in the GRASS 8 Programmer’s Manual, section &quot;Vector library topology management&quot;. <br/>
</p>
<pre>v.build map=urbanarea option=dump
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.build.all,</i> <i>v.build.polylines,</i> <i>v.edit,</i> <i>v.split,</i> <i>v.support</i> <i></i></p>
<p>See also <i>wxGUI vector digitizer</i>.</p> <h2>AUTHORS</h2>
<p>Dave Gerdes, U.S.Army Construction Engineering Research Laboratory, <br/> Michael Higgins, U.S.Army Construction Engineering Research Laboratory, <br/> Radim Blazek, ITC-irst, Trento, Italy</p> <h2>SOURCE CODE</h2>
<p>Available at: v.build source code (history)</p>
<p>Latest change: Thursday May 07 14:38:34 2026 in commit: b28fe3135a09de48c06efbbcc108dd7c7e57223f</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

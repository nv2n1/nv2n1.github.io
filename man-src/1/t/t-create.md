---
title: "t.create(1)"
name: "t-create"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-create/"
description: "t.create – Creates a space time dataset."
---

<p><i></i><b>t.create</b> - Creates a space time dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, map management, create, time</p> <h2>SYNOPSIS</h2>
<p>t.create t.create --help t.create output=name [type=name] [temporaltype=name] semantictype=string title=string description=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time dataset</dd> 
<dt><b>type</b>=<i>name</i></dt> 
<dd>Type of the output space time dataset <br/> Options: <i>strds, stvds, str3ds</i> <br/> Default: <i>strds</i></dd> 
<dt><b>temporaltype</b>=<i>name</i></dt> 
<dd>The temporal type of the space time dataset <br/> Options: <i>absolute, relative</i> <br/> Default: <i>absolute</i></dd> 
<dt><b>semantictype</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Semantic type of the space time dataset <br/> Options: <i>min, max, sum, mean</i> <br/> Default: <i>mean</i></dd> 
<dt><b>title</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Title of the new space time dataset</dd> 
<dt><b>description</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Description of the new space time dataset</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.create</i> is used to create space time datasets of type raster (STRDS), 3D raster (STR3DS) and vector (STVDS).</p>
<p>Space time datasets represent spatio-temporal fields in the temporal GRASS framework. They are designed to collect any amount of time stamped maps with time intervals and time instances. The temporal type of a space time dataset can be absolute (means with a fixed date) or relative (only sequential maps) and must be set during dataset creation along with the name and the description.</p>
<p>Time stamped maps can registered in and unregistered from space time datasets. The spatio-temporal extent as well as the metadata of a space time dataset is derived from its registered maps. Hence the metadata is dependent from the dataset type (raster, 3D raster, vector).</p> <h2>EXAMPLE</h2> <h3>Absolute STRDS dataset</h3>
<p>Create a raster space time datasets <br/>
</p>
<pre>t.create type=strds temporaltype=absolute \
         output=precipitation_monthly \
         title=&quot;Monthly precipitation&quot; \
         description=&quot;Dataset with monthly precipitation&quot;
</pre> <h3>Relative STVDS dataset</h3>
<p>Create a vector space time datasets <br/>
</p>
<pre>t.create type=stvds temporaltype=relative \
         output=precipitation_monthly_30y \
         title=&quot;Monthly precipitation 30 years&quot; \
         description=&quot;Test dataset with monthly average \
         precipitation in the last 30 year&quot;
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.register,</i> <i>t.remove,</i> <i>t.info</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.create source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

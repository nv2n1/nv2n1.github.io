---
title: "t.rast.import(1)"
name: "t-rast-import"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-import/"
description: "t.rast.import – Imports space time raster dataset."
---

<p><i></i><b>t.rast.import</b> - Imports space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, import, raster, time, create project</p> <h2>SYNOPSIS</h2>
<p>t.rast.import t.rast.import --help t.rast.import [-rleoc] input=name output=name [basename=string] directory=name [title=string] [description=string] [project=string] [memory=memory in MB] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Set the current region from the last map that was imported</dd> 
<dt><b>-l</b></dt> 
<dd>Link the raster files using r.external</dd> 
<dt><b>-e</b></dt> 
<dd>Extend project extents based on new dataset</dd> 
<dt><b>-o</b></dt> 
<dd>Override projection check (use current projects’s CRS) <br/> Assume that the dataset has same coordinate reference system as the current location</dd> 
<dt><b>-c</b></dt> 
<dd>Create the project specified by the &quot;project&quot; parameter and exit. Do not import the space time raster datasets.</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input file</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output space time raster dataset</dd> 
<dt><b>basename</b>=<i>string</i></dt> 
<dd>Basename of the new generated output maps <br/> A numerical suffix separated by an underscore will be attached to create a unique identifier</dd> 
<dt><b>directory</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Path to the extraction directory <br/> Default: <i>/tmp</i></dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title of the new space time dataset</dd> 
<dt><b>description</b>=<i>string</i></dt> 
<dd>Description of the new space time dataset</dd> 
<dt><b>project</b>=<i>string</i></dt> 
<dd>Create a new project and import the data into it. Do not run this module in parallel or interrupt it when a new project should be created</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.import</i> imports a space time raster dataset archive that was exported with t.rast.export.</p> <h2>NOTES</h2>
<p>Optionally a base map name can be provided to avoid that existing raster maps are overwritten by the map names that are used in the STRDS archive.</p>
<p>The <b>directory</b> is used as work directory in case of import but can also be used as a data directory when using GeoTIFF for the data exchange.</p> <h2>EXAMPLE</h2>
<p>The North Carolina space time dataset contains a data package called <i>lst_daily.tar.bzip2</i> with daily data from MODIS LST. Import it by running: <br/>
</p>
<pre>t.rast.import input=lst_daily.tar.bzip2 output=lst_daily \
              basename=lst directory=/tmp
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.export,</i> <i>t.create,</i> <i>t.info,</i> <i>r.in.gdal,</i> <i>r.unpack,</i> <i>t.vect.import</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.import source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

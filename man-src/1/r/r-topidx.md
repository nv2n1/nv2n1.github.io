---
title: "r.topidx(1)"
name: "r-topidx"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-topidx/"
description: "r.topidx – Creates a topographic index (wetness index) raster map from an elevation raster map."
---

<p><i></i><b>r.topidx</b> - Creates a topographic index (wetness index) raster map from an elevation raster map.</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, wetness, topographic index</p> <h2>SYNOPSIS</h2>
<p>r.topidx r.topidx --help r.topidx input=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input elevation raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output topographic index raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.topidx</i> creates topographic index (wetness index), ln(a/tan(beta)), map from elevation map where</p> <ul> <li>a: the area of the hillslope per unit contour length that drains through any point,</li> <li>tan(beta): the local surface topographic slope (delta vertical) / (delta horizontal).</li>
</ul> <p>Input maps may have NULL values. For example, if you have a raster mask set for a watershed (using basin map from <i>r.water.outlet</i>), the following command will create a masked elevation map (belev): <br/>
</p>
<pre>r.mapcalc &quot;belev = if(isnull(basin), basin, elev)&quot;
</pre>
<p><i>r.stats -Anc</i> prints out averaged statistics for topographic index.</p>
<p>Lat/long projects are not supported. If data is not projected, please create a new project with a projected coordinate reference system and reproject the data there. Please run <i>r.topidx</i> from that project.</p> <h2>EXAMPLE</h2>
<p>Running the command below will generate the topographic index map shown in the figure: <br/>
</p>
<pre>g.region raster=elevation -p
r.topidx input=elevation output=topidx_elevation
</pre><p><i>Figure: topographic index map derived from elevation map</i></p> <h2>REFERENCES</h2>
<p>Cho, H., 2000. GIS Hydrological Modeling System by Using Programming Interface of GRASS. Master’s Thesis, Department of Civil Engineering, Kyungpook National University, Korea.</p>
<p>Moore, I.D., R.B. Grayson, and A.R. Ladson, 1991. Digital Terrain Modeling: A Review of Hydrological, Geomorphological, and Biological Applications. Hydrological Processes 5:3-30.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.topmodel,</i> <i>r.water.outlet,</i> <i>r.mapcalc</i> <i></i> <br/> Known issues</p> <h2>AUTHORS</h2>
<p>Huidae Cho <br/> Hydro Laboratory, Kyungpook National University, South Korea</p>
<p>Based on GRIDATB.FOR by Keith Beven.</p> <h2>SOURCE CODE</h2>
<p>Available at: r.topidx source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

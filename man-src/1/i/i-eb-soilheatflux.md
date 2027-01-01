---
title: "i.eb.soilheatflux(1)"
name: "i-eb-soilheatflux"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-eb-soilheatflux/"
description: "i.eb.soilheatflux – Soil heat flux approximation (Bastiaanssen, 1995)."
---

<p><i></i><b>i.eb.soilheatflux</b> - Soil heat flux approximation (Bastiaanssen, 1995).</p> <h2>KEYWORDS</h2>
<p>imagery, energy balance, soil heat flux, SEBAL</p> <h2>SYNOPSIS</h2>
<p>i.eb.soilheatflux i.eb.soilheatflux --help i.eb.soilheatflux [-r] albedo=name ndvi=name temperature=name netradiation=name localutctime=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>HAPEX-Sahel empirical correction (Roerink, 1995)</dd> 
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
<dt><b>albedo</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of albedo raster map [0.0;1.0]</dd> 
<dt><b>ndvi</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of NDVI raster map [-1.0;+1.0]</dd> 
<dt><b>temperature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of Surface temperature raster map [K]</dd> 
<dt><b>netradiation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of Net Radiation raster map [W/m2]</dd> 
<dt><b>localutctime</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of time of satellite overpass raster map [local time in UTC]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.eb.soilheatflux</i> calculates the soil heat flux approximation (g0) after Bastiaanssen (1995). The main reference for implementation is Alexandridis, 2009. It takes input of Albedo, NDVI, Surface Skin temperature, Net Radiation (see <i>r.sun</i>), time of satellite overpass, and a flag for the Roerink empirical modification from the HAPEX-Sahel experiment. The &quot;time of satellite overpass&quot; map can be obtained as follows:</p> <ul> <li>MODIS: a related sub dataset is included in each HDF file, and simply to be imported as a raster map;</li> <li>Landsat: to be generated as map from the overpass time stored in the metadata file (given in Greenwich Mean Time - GMT), see below.</li>
</ul><p>For Landsat, the overpass map can be computed by using a two-step method:
</p><pre># 1) extract the overpass time in GMT from metadata file
i.landsat.toar -p input=dummy output=dummy2 \
   metfile=LC81250452013338LGN00_MTL.txt lsatmet=time
# ... in this example approx. 03:12am GMT
# 2) create map for computational region of Landsat scene
g.region rast=LC81250452013338LGN00_B4 -p
r.mapcalc &quot;overpasstime = 3.211328&quot;
</pre> <h2>REFERENCES</h2>
<p>Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. (PDF)</p>
<p>Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11,2004.</p>
<p>Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 2009, 1, 445-465. (PDF)</p>
<p>Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.sun,</i> <i>i.albedo,</i> <i>i.emissivity,</i> <i>i.eb.hsebal01,</i> <i>i.eb.evapfr</i> <i>i.landsat.toar</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, Asian Institute of Technology, Thailand</p> <h2>SOURCE CODE</h2>
<p>Available at: i.eb.soilheatflux source code (history)</p>
<p>Latest change: Tuesday Jun 24 19:50:46 2025 in commit: 48219eb35dc74b741d553152a17f70b0070e37e1</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

---
title: "i.eb.netrad(1)"
name: "i-eb-netrad"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-eb-netrad/"
description: "i.eb.netrad – Net radiation approximation (Bastiaanssen, 1995)."
---

<p><i></i><b>i.eb.netrad</b> - Net radiation approximation (Bastiaanssen, 1995).</p> <h2>KEYWORDS</h2>
<p>imagery, energy balance, net radiation, SEBAL</p> <h2>SYNOPSIS</h2>
<p>i.eb.netrad i.eb.netrad --help i.eb.netrad albedo=name ndvi=name temperature=name localutctime=name temperaturedifference2m=name emissivity=name transmissivity_singleway=name dayofyear=name sunzenithangle=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of surface temperature raster map [K]</dd> 
<dt><b>localutctime</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of time of satellite overpass raster map [local time in UTC]</dd> 
<dt><b>temperaturedifference2m</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the difference map of temperature from surface skin to about 2 m height [K]</dd> 
<dt><b>emissivity</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the emissivity map [-]</dd> 
<dt><b>transmissivity_singleway</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the single-way atmospheric transmissivitymap [-]</dd> 
<dt><b>dayofyear</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the Day Of Year (DOY) map [-]</dd> 
<dt><b>sunzenithangle</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the sun zenith angle map [degrees]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output net radiation layer</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.eb.netrad</i> calculates the net radiation at the time of satellite overpass, the way it is in the SEBAL model of Bastiaanssen (1995). It takes input of Albedo, NDVI, Surface Skin temperature, time of satellite overpass, surface emissivity, difference of temperature from surface skin and about 2 m height (dT), instantaneous satellite overpass single-way atmospheric transmissivity (tsw), Day of Year (DOY), and sun zenith angle.</p> <h2>NOTES</h2>
<p>In the old methods, dT was taken as flat images (dT=5.0), if you don’t have a dT map from ground data, you would want to try something in this line, this is to calculate atmospherical energy balance. In the same way, a standard tsw is used in those equations. Refer to r_net.c for that and for other non-used equations, but stored in there for further research convenience.</p> <h2>TODO</h2>
<p>Add more explanations.</p> <h2>REFERENCES</h2> <ul> <li>Bastiaanssen, W.G.M., 1995. Regionalization of surface flux densities and moisture indicators in composite terrain; a remote sensing approach under clear skies in mediterranean climates. PhD thesis, Wageningen Agricultural Univ., The Netherland, 271 pp. (PDF)</li> <li>Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. (PDF)</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.eb.soilheatflux,</i> <i>i.eb.hsebal01,</i> <i>i.albedo</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, International Rice Research Institute, The Philippines</p> <h2>SOURCE CODE</h2>
<p>Available at: i.eb.netrad source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

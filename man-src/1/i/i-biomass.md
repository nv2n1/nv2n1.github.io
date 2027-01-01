---
title: "i.biomass(1)"
name: "i-biomass"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-biomass/"
description: "i.biomass – Computes biomass growth, precursor of crop yield calculation."
---

<p><i></i><b>i.biomass</b> - Computes biomass growth, precursor of crop yield calculation.</p> <h2>KEYWORDS</h2>
<p>imagery, biomass, FPAR, yield</p> <h2>SYNOPSIS</h2>
<p>i.biomass i.biomass --help i.biomass fpar=name lightuse_efficiency=name latitude=name dayofyear=name transmissivity_singleway=name water_availability=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>fpar</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of fPAR raster map</dd> 
<dt><b>lightuse_efficiency</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of light use efficiency raster map (UZB:cotton=1.9)</dd> 
<dt><b>latitude</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of degree latitude raster map [dd.ddd]</dd> 
<dt><b>dayofyear</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of Day of Year raster map [1-366]</dd> 
<dt><b>transmissivity_singleway</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of single-way transmissivity raster map [0.0-1.0]</dd> 
<dt><b>water_availability</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Value of water availability raster map [0.0-1.0]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output daily biomass growth raster map [kg/ha/d]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.biomass</i> calculates the biomass growth for a day after [1][2]. Input:</p> <ul> <li>fPAR, the modified Photosynthetic Active Radiation for crops.</li> <li>Light Use Efficiency [0.0-1.0], in Uzbekistan cotton is at 1.9 most of the time.</li> <li>Latitude [0.0-90.0], from <i>r.latlong</i>.</li> <li>DOY [1-366].</li> <li>Transmissivity of the atmosphere single-way [0.0-1.0], mostly around 0.7+ in clear sky.</li> <li>Water availability [0.0-1.0], possibly using direct output from <i>i.eb.evapfr</i>.</li>
</ul> <h2>NOTES</h2>
<p><i>i.biomass</i> can use the output of <i>i.eb.evapfr</i> directly as water availability input.</p> <h2>TODO</h2>
<p>Remove Latitude, DOY and Tsw from input and replace with a raster input compatible with <i>r.sun</i> output.</p> <h2>REFERENCES</h2>
<p>[1] Bastiaanssen, W.G.M., Ali, S., 2002. A new crop yield forecasting model based on satellite measurements applied across the Indus Basin, Pakistan. Agriculture, Ecosystems and Environment, 94(3):321-340. (PDF)</p>
<p>[2] Chemin, Y., Platonov, A., Abdullaev, I., Ul-Hassan, M. 2005. Supplementing farm level water productivity assessment by remote sensing in transition economies. Water International. 30(4):513-521.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.eb.evapfr,</i> <i>r.latlong,</i> <i>r.sun</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, Bec de Mortagne, France</p> <h2>SOURCE CODE</h2>
<p>Available at: i.biomass source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

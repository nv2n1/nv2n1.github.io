---
title: "i.evapo.pt(1)"
name: "i-evapo-pt"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-evapo-pt/"
description: "i.evapo.pt – Computes evapotranspiration calculation Priestley and Taylor formulation, 1972."
---

<p><i></i><b>i.evapo.pt</b> - Computes evapotranspiration calculation Priestley and Taylor formulation, 1972.</p> <h2>KEYWORDS</h2>
<p>imagery, evapotranspiration</p> <h2>SYNOPSIS</h2>
<p>i.evapo.pt i.evapo.pt --help i.evapo.pt [-z] net_radiation=name soil_heatflux=name air_temperature=name atmospheric_pressure=name priestley_taylor_coeff=float output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Set negative ETa to zero</dd> 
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
<dt><b>net_radiation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input net radiation raster map [W/m2]</dd> 
<dt><b>soil_heatflux</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input soil heat flux raster map [W/m2]</dd> 
<dt><b>air_temperature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input air temperature raster map [K]</dd> 
<dt><b>atmospheric_pressure</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input atmospheric pressure raster map [millibars]</dd> 
<dt><b>priestley_taylor_coeff</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Priestley-Taylor coefficient <br/> Default: <i>1.26</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of output evapotranspiration raster map [mm/d]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.evapo.pt</i> Calculates the diurnal evapotranspiration after Prestley and Taylor (1972). The Priestley-Taylor model (Priestley and Taylor, 1972) is a modification of Penman’s more theoretical equation.</p> <h2>NOTES</h2>
<p>RNETD optional output from <i>i.evapo.potrad</i> is giving good results as input for net radiation in this module.</p>
<p>Alpha values:</p> <ul> <li>1.32 for estimates from vegetated areas as a result of the increase in surface roughness (Morton, 1983; Brutsaert and Stricker, 1979)</li> <li>1.26 is applicable in humid climates (De Bruin and Keijman, 1979; Stewart and Rouse, 1976; Shuttleworth and Calder, 1979), and temperate hardwood swamps (Munro, 1979)</li> <li>1.74 has been recommended for estimating potential evapotranspiration in more arid regions (ASCE, 1990). This worked well in Greece with University of Thessaloniki.</li>
</ul><p>Alpha values extracted from: Watflood manual.</p><h2>SEE ALSO</h2>
<p><i></i> <i>i.evapo.mh,</i> <i>i.evapo.pm,</i> <i>i.evapo.time,</i> <i>i.eb.netrad,</i> <i>r.sun</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, GRASS Development Team, 2007-08</p> <h2>SOURCE CODE</h2>
<p>Available at: i.evapo.pt source code (history)</p>
<p>Latest change: Thursday Jun 26 21:25:27 2025 in commit: 3ec2b13945d963db69544e3fc9339fbff72f33f3</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

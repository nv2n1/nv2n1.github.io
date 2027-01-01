---
title: "i.eb.hsebal01(1)"
name: "i-eb-hsebal01"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-eb-hsebal01/"
description: "i.eb.hsebal01 – Computes sensible heat flux iteration SEBAL 01."
---

<p><i></i><b>i.eb.hsebal01</b> - Computes sensible heat flux iteration SEBAL 01.</p> <h2>KEYWORDS</h2>
<p>imagery, energy balance, soil moisture, evaporative fraction, SEBAL</p> <h2>SYNOPSIS</h2>
<p>i.eb.hsebal01 i.eb.hsebal01 --help i.eb.hsebal01 [-ac] netradiation=name soilheatflux=name aerodynresistance=name temperaturemeansealevel=name vapourpressureactual=name frictionvelocitystar=float [row_wet_pixel=float] [column_wet_pixel=float] [row_dry_pixel=float] [column_dry_pixel=float] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Automatic wet/dry pixel (careful!)</dd> 
<dt><b>-c</b></dt> 
<dd>Dry/Wet pixels coordinates are in image projection, not row/col</dd> 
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
<dt><b>netradiation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of instantaneous net radiation raster map [W/m2]</dd> 
<dt><b>soilheatflux</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of instantaneous soil heat flux raster map [W/m2]</dd> 
<dt><b>aerodynresistance</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of aerodynamic resistance to heat momentum raster map [s/m]</dd> 
<dt><b>temperaturemeansealevel</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of altitude corrected surface temperature raster map [K]</dd> 
<dt><b>vapourpressureactual</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the actual vapour pressure (e_act) map [KPa]</dd> 
<dt><b>frictionvelocitystar</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Value of the height independent friction velocity (u*) [m/s] <br/> Default: <i>0.32407</i></dd> 
<dt><b>row_wet_pixel</b>=<i>float</i></dt> 
<dd>Row value of the wet pixel</dd> 
<dt><b>column_wet_pixel</b>=<i>float</i></dt> 
<dd>Column value of the wet pixel</dd> 
<dt><b>row_dry_pixel</b>=<i>float</i></dt> 
<dd>Row value of the dry pixel</dd> 
<dt><b>column_dry_pixel</b>=<i>float</i></dt> 
<dd>Column value of the dry pixel</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output sensible heat flux raster map [W/m2]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.eb.hsebal01</i> will calculate the sensible heat flux map (h0), given both maps of Net Radiation and soil Heat flux (Rn, g0) at instantaneous time, the surface roughness (z0m), a map of the altitude corrected temperature (t0dem), a point data of the frictional velocity (u*), a value of actual vapour pressure (ea[KPa]) and the (x,y) pairs for wet and dry pixels. Full process will need those:</p> <ul> <li><i>i.vi</i>, <i>i.albedo</i>, <i>r.latlong</i>, <i>i.emissivity</i></li> <li><i>i.evapo.potrad</i> (GRASS Addon)</li> <li><i>i.eb.netrad</i>, <i>i.eb.soilheatflux</i>, <i>i.eb.hsebal01</i></li> <li><i>i.eb.evapfr</i>, <i>i.eb.eta</i></li>
</ul><p>(for time integration: <i>i.evapo.time_integration</i>)</p><p><i>i.eb.hsebal01</i> performs the computation of <i>sensible heat flux</i> [W/m2] after Bastiaanssen, 1995 in [1], used in this form in 2001 by [2]. Implemented in this code in [3].</p> <h2>NOTES</h2> <ul> <li>z0m can be alculated by <i>i.eb.z0m</i> or <i>i.eb.z0m0</i> (GRASS Addons).</li> <li>ea can be calculated with standard meteorological data. <br/> eoTmin=0.6108*EXP(17.27*Tmin/(Tmin+237.3)) <br/> eoTmax=0.6108*EXP(17.27*Tmax/(Tmax+237.3)) <br/> ea=(RH/100)/((eoTmin+eoTmax)/2)</li> <li>t0dem = surface temperature + (altitude * 0.627 / 100)</li>
</ul> <h2>REFERENCES</h2>
<p>[1] Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. (PDF)</p>
<p>[2] Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11,2004.</p>
<p>[3] Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 2009, 1, 445-465. (PDF)</p>
<p>[4] Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.eb.soilheatflux,</i> <i>i.eb.evapfr</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, International Rice Research Institute, Los Banos, The Philippines.</p>
<p>Contact: Yann Chemin</p> <h2>SOURCE CODE</h2>
<p>Available at: i.eb.hsebal01 source code (history)</p>
<p>Latest change: Thursday Jul 10 08:15:30 2025 in commit: 221d8f7997f68cab15a84350d572e77b6e6bdc37</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

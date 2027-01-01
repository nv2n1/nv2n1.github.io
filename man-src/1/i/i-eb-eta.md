---
title: "i.eb.eta(1)"
name: "i-eb-eta"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-eb-eta/"
description: "i.eb.eta – Actual evapotranspiration for diurnal period (Bastiaanssen, 1995)."
---

<p><i></i><b>i.eb.eta</b> - Actual evapotranspiration for diurnal period (Bastiaanssen, 1995).</p> <h2>KEYWORDS</h2>
<p>imagery, energy balance, actual evapotranspiration, SEBAL</p> <h2>SYNOPSIS</h2>
<p>i.eb.eta i.eb.eta --help i.eb.eta netradiationdiurnal=name evaporativefraction=name temperature=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>netradiationdiurnal</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the diurnal net radiation map [W/m2] <br/> Default: <i>rnetday</i></dd> 
<dt><b>evaporativefraction</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the evaporative fraction map [-] <br/> Default: <i>evapfr</i></dd> 
<dt><b>temperature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the surface skin temperature [K] <br/> Default: <i>tempk</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of the output actual evapotranspiration layer [mm/d]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.eb.eta</i> calculates the actual evapotranspiration (ETa ; mm/d) for diurnal period after [1], implemented in [3]. It takes input of Diurnal Net Radiation (see <i>r.sun</i>), evaporative fraction (see <i>i.eb.evapfr</i>) and surface skin temperature.</p> <h2>NOTES</h2>
<p>Full ETa processing will need those:</p> <ul> <li><i>i.vi</i>, <i>i.albedo</i>, <i>r.latlong</i>, <i>i.emissivity</i></li> <li><i>i.evapo.potrad</i> (GRASS Addon)</li> <li><i>i.eb.netrad</i>, <i>i.eb.soilheatflux</i>, <i>i.eb.hsebal01</i></li> <li><i>i.eb.evapfr</i>, <i>i.eb.eta</i></li>
</ul><p>(for time integration: <i>i.evapo.time_integration</i>)</p><p>For more details on the algorithms see [1][2][3][4].</p> <h2>REFERENCES</h2>
<p>[1] Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. (PDF)</p>
<p>[2] Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11,2004.</p>
<p>[3] Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 2009, 1, 445-465. (PDF)</p>
<p>[4] Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.sun,</i> <i>i.eb.evapfr,</i> <i>i.eb.netrad</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, Asian Institute of Technology, Thailand</p> <h2>SOURCE CODE</h2>
<p>Available at: i.eb.eta source code (history)</p>
<p>Latest change: Thursday Jun 26 21:25:27 2025 in commit: 3ec2b13945d963db69544e3fc9339fbff72f33f3</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

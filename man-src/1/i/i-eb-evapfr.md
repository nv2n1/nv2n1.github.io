---
title: "i.eb.evapfr(1)"
name: "i-eb-evapfr"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-eb-evapfr/"
description: "i.eb.evapfr – Computes evaporative fraction and root zone soil moisture."
---

<p><i></i><b>i.eb.evapfr</b> - Computes evaporative fraction and root zone soil moisture.</p> <h2>KEYWORDS</h2>
<p>imagery, energy balance, soil moisture, evaporative fraction, SEBAL</p> <h2>SYNOPSIS</h2>
<p>i.eb.evapfr i.eb.evapfr --help i.eb.evapfr [-m] netradiation=name soilheatflux=name sensibleheatflux=name evaporativefraction=name [soilmoisture=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Root zone soil moisture output (Makin, Molden and Bastiaanssen, 2001)</dd> 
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
<dd>Name of Net Radiation raster map [W/m2]</dd> 
<dt><b>soilheatflux</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of soil heat flux raster map [W/m2]</dd> 
<dt><b>sensibleheatflux</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of sensible heat flux raster map [W/m2]</dd> 
<dt><b>evaporativefraction</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output evaporative fraction raster map</dd> 
<dt><b>soilmoisture</b>=<i>name</i></dt> 
<dd>Name for output root zone soil moisture raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.eb.evapfr</i> calculates the evaporative fraction after Bastiaanssen 1995. The main implementation follows Alexandridis et al. (2009). The module takes as input the net radiation (see <i>r.sun</i>, <i>i.eb.netrad</i>), soil heat flux (see <i>i.eb.soilheatflux</i>) and sensible heat flux (see <i>i.eb.hsebal01</i>). A flag adds a root zone empirical soil moisture output from the article of Bastiaanssen, et al. (2000).</p> <h2>REFERENCES</h2>
<p>Bastiaanssen, W.G.M., 1995. Estimation of Land surface parameters by remote sensing under clear-sky conditions. PhD thesis, Wageningen University, Wageningen, The Netherlands. (PDF)</p>
<p>Bastiaanssen, W.G.M., Molden, D.J., Makin, I.W., 2000. Remote sensing for irrigated agriculture: examples from research and possible applications. Agricultural water management 46.2: 137-155.</p>
<p>Chemin Y., Alexandridis T.A., 2001. Improving spatial resolution of ET seasonal for irrigated rice in Zhanghe, China. Asian Journal of Geoinformatics. 5(1):3-11.</p>
<p>Alexandridis T.K., Cherif I., Chemin Y., Silleos N.G., Stavrinos E., Zalidis G.C., 2009. Integrated methodology for estimating water use in Mediterranean agricultural areas. Remote Sensing. 1, 445-465. (PDF)</p>
<p>Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.eb.hsebal01,</i> <i>i.eb.netrad,</i> <i>i.eb.soilheatflux,</i> <i>r.sun</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, Asian Institute of Technology, Thailand</p> <h2>SOURCE CODE</h2>
<p>Available at: i.eb.evapfr source code (history)</p>
<p>Latest change: Wednesday May 07 12:54:49 2025 in commit: 6b2b2553b3c72a32fb9c4ee6ba3110239c361f10</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

---
title: "i.evapo.mh(1)"
name: "i-evapo-mh"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-evapo-mh/"
description: "i.evapo.mh – Computes evapotranspiration calculation modified or original Hargreaves formulation, 2001."
---

<p><i></i><b>i.evapo.mh</b> - Computes evapotranspiration calculation modified or original Hargreaves formulation, 2001.</p> <h2>KEYWORDS</h2>
<p>imagery, evapotranspiration</p> <h2>SYNOPSIS</h2>
<p>i.evapo.mh i.evapo.mh --help i.evapo.mh [-zhs] netradiation_diurnal=name average_temperature=name minimum_temperature=name maximum_temperature=name [precipitation=name] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Set negative ETa to zero</dd> 
<dt><b>-h</b></dt> 
<dd>Use original Hargreaves (1985)</dd> 
<dt><b>-s</b></dt> 
<dd>Use Hargreaves-Samani (1985)</dd> 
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
<dt><b>netradiation_diurnal</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input diurnal net radiation raster map [W/m2/d]</dd> 
<dt><b>average_temperature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input average air temperature raster map [C]</dd> 
<dt><b>minimum_temperature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input minimum air temperature raster map [C]</dd> 
<dt><b>maximum_temperature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input maximum air temperature raster map [C]</dd> 
<dt><b>precipitation</b>=<i>name</i></dt> 
<dd>Name of precipitation raster map [mm/month] <br/> Disabled for original Hargreaves (1985)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map [mm/d]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.evapo.mh</i> calculates the reference evapotranspiration (ET) after Hargreaves et al. (1985), Hargreaves and Samani (1985) and the Modified Hargreaves version found in Droogers and Allen (2002).</p> <h2>REFERENCES</h2> <ul> <li>Hargreaves GL, Hargreaves GH, Riley JP, 1985. Agricultural benefits for Senegal River Basin. Journal of Irrigation and Drainange Engineering, ASCE, 111(2):113-124.</li> <li>Droogers P, Allen RG, 2002. Towards a simplified global reference evapotranspiration equation. Irrigation Science.</li> <li>Droogers, P., Allen RG. 2002. Estimating reference evapotranspiration under inaccurate data conditions. Irrigation and Drainage Systems 16: 33-45.</li> <li>Hargreaves GH, Samani ZA, 1985. Reference crop evapotranspiration from ambient air temperature. American Society of Agricultural Engineers (Microfiche collection)(USA). no. fiche no. 85-2517.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.evapo.pt,</i> <i>i.evapo.pm,</i> <i>i.evapo.time,</i> <i>r.sun</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, GRASS Development team, 2007-2016</p> <h2>SOURCE CODE</h2>
<p>Available at: i.evapo.mh source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

---
title: "i.evapo.time(1)"
name: "i-evapo-time"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-evapo-time/"
description: "i.evapo.time – Computes temporal integration of satellite ET actual (ETa) following the daily ET reference (ETo) from meteorological station(s)."
---

<p><i></i><b>i.evapo.time</b> - Computes temporal integration of satellite ET actual (ETa) following the daily ET reference (ETo) from meteorological station(s).</p> <h2>KEYWORDS</h2>
<p>imagery, evapotranspiration</p> <h2>SYNOPSIS</h2>
<p>i.evapo.time i.evapo.time --help i.evapo.time eta=name[,name,...] eta_doy=name[,name,...] eto=name[,name,...] eto_doy_min=float start_period=float end_period=float output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>eta</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Names of satellite ETa raster maps [mm/d or cm/d]</dd> 
<dt><b>eta_doy</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Names of satellite ETa Day of Year (DOY) raster maps [0-400] [-]</dd> 
<dt><b>eto</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Names of meteorological station ETo raster maps [0-400] [mm/d or cm/d]</dd> 
<dt><b>eto_doy_min</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Value of DOY for ETo first day</dd> 
<dt><b>start_period</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Value of DOY for the first day of the period studied</dd> 
<dt><b>end_period</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Value of DOY for the last day of the period studied</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.evapo.time</i> (i.evapo.time_integration) integrates ETa in time following a reference ET (typically) from a set of meteorological stations dataset. Inputs:</p> <ul> <li>ETa images</li> <li>ETa images DOY (Day of Year)</li> <li>ETo images</li> <li>ETo DOYmin as a single value</li>
</ul><p>Method:</p><dl> 
<dt><b>1</b></dt> 
<dd>each ETa pixel is divided by the same day ETo and become ETrF</dd> 
<dt><b>2</b></dt> 
<dd>each ETrF pixel is multiplied by the ETo sum for the representative days</dd> 
<dt><b>3</b></dt> 
<dd>Sum all n temporal [ETrF*ETo_sum] pixels to make a summed(ET) in [DOYmin;DOYmax]</dd>
</dl>
<p>representative days calculation: let assume i belongs to range [DOYmin;DOYmax] <br/>
</p>
<pre>DOYbeforeETa[i] = ( DOYofETa[i] - DOYofETa[i-1] ) / 2
DOYafterETa[i] = ( DOYofETa[i+1] - DOYofETa[i] ) / 2
</pre> <h2>NOTES</h2>
<p>ETo images preparation: If you only have one meteorological station data set, the easiest way is: <br/>
</p>
<pre>n=0
for ETo_val in Eto[1] Eto[2] ...
do
    r.mapcalc &quot;eto$n = $ETo_val&quot;
    `expr n = n + 1`
done
</pre>
<p>with Eto[1], Eto[2], etc being a simple copy and paste from your data file of all ETo values separated by an empty space from each other.</p>
<p>If you have several meteorological stations data, then you need to grid them by generating Thiessen polygons or using different interpolation methods for each day.</p>
<p>For multi-year calculations, just continue incrementing DOY values above 366, it will continue working, up to maximum input of 400 satellite images.</p>
<p><i>This is an example of a temporal integration from a weather station as done by</i> <i>Chemin and Alexandridis (2004)</i></p> <h2>References</h2>
<p>Chemin and Alexandridis, 2004. Spatial Resolution Improvement of Seasonal Evapotranspiration for Irrigated Rice, Zhanghe Irrigation District, Hubei Province, China. Asian Journal of Geoinformatics, Vol. 5, No. 1, September 2004 (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.eb.eta,</i> <i>i.evapo.mh,</i> <i>i.evapo.pt,</i> <i>i.evapo.pm,</i> <i>r.sun</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, International Rice Research Institute, The Philippines</p> <h2>SOURCE CODE</h2>
<p>Available at: i.evapo.time source code (history)</p>
<p>Latest change: Thursday Jun 26 21:25:27 2025 in commit: 3ec2b13945d963db69544e3fc9339fbff72f33f3</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

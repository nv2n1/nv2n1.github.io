---
title: "r.uslek(1)"
name: "r-uslek"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-uslek/"
description: "r.uslek – Computes USLE Soil Erodibility Factor (K)."
---

<p><i></i><b>r.uslek</b> - Computes USLE Soil Erodibility Factor (K).</p> <h2>KEYWORDS</h2>
<p>raster, hydrology, soil, erosion</p> <h2>SYNOPSIS</h2>
<p>r.uslek r.uslek --help r.uslek psand=name pclay=name psilt=name pomat=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>psand</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of soil sand fraction raster map [0.0-1.0]</dd> 
<dt><b>pclay</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of soil clay fraction raster map [0.0-1.0]</dd> 
<dt><b>psilt</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of soil silt fraction raster map [0.0-1.0]</dd> 
<dt><b>pomat</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of soil organic matter raster map [0.0-1.0]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output USLE K factor raster map [t.ha.hr/ha.MJ.mm]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.uslek</i> calculates the USLE K factor, that is the Soil Erodibility Factor. It takes input of soil texture classes (sand, clay, silt) and organic matter, all in range of [0.0-1.0]. The FAO World Soil CD documentation was used to produce the conversion system between soil textures and soil classes. The soil classes are in number of 12 and apparently come from a USDA publication of 1951 (p.209). Once the soil classes have been identified (by vector cross-products tests), a general conversion table was applied for transforming soil classes into K factor.</p> <h2>NOTES</h2>
<p><i>r.watershed</i> provides for USLE L, S, LS factors.</p> <h2>EXAMPLE</h2>
<p>Calculate the USLE K factor (synthetic values, North Carolina sample dataset): <br/>
</p>
<pre># NC data: simulation
g.region rural_1m -p
r.mapcalc &quot;sand  = 0.11&quot;
r.mapcalc &quot;clay  = 0.47&quot;
r.mapcalc &quot;silt  = 0.42&quot;
r.mapcalc &quot;organ = 0.0136&quot;
r.uslek psand=sand pclay=clay psilt=silt pomat=organ output=usle_k
r.univar usle_k
# Result: uslek = 0.25
</pre>
<p>Example with small variations (condition: d_sand + d_clay + d_silt =&gt; 1.0) <br/>
</p>
<pre># NC data: simulation
r.mapcalc -s &quot;sand_r = rand(0.09,0.13)&quot;
r.mapcalc -s &quot;clay_r = rand(0.45,0.49)&quot;
r.mapcalc -s &quot;silt_r = rand(0.40,0.44)&quot;
r.mapcalc -s &quot;organ  = rand(0.01,0.70)&quot;
r.mapcalc &quot;temp_sum = sand_r + clay_r + silt_r&quot;
r.mapcalc &quot;sand = sand_r / temp_sum&quot;
r.mapcalc &quot;clay = clay_r / temp_sum&quot;
r.mapcalc &quot;silt = silt_r / temp_sum&quot;
r.mapcalc &quot;test = sand + clay + silt&quot;
r.info -r test
g.remove -f rast name=sand_r,clay_r,silt_r,temp_sum,test
r.uslek psand=sand pclay=clay psilt=silt pomat=organ output=usle_k
r.univar usle_k
# Result: uslek =  variable values
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.usler,</i> <i>r.watershed</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin, SIC-ISDC, Turkmenistan</p> <h2>SOURCE CODE</h2>
<p>Available at: r.uslek source code (history)</p>
<p>Latest change: Friday Mar 07 07:39:48 2025 in commit: e1e37d87e78212dfcf4c97aaf32c54042adbd2b0</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

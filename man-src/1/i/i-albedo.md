---
title: "i.albedo(1)"
name: "i-albedo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-albedo/"
description: "i.albedo – Computes broad band albedo from surface reflectance."
---

<p><i></i><b>i.albedo</b> - Computes broad band albedo from surface reflectance.</p> <h2>KEYWORDS</h2>
<p>imagery, albedo, reflectance, satellite, Landsat, ASTER, AVHRR, MODIS</p> <h2>SYNOPSIS</h2>
<p>i.albedo i.albedo --help i.albedo [-mnl8acd] input=name[,name,...] output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>MODIS (7 input bands:1,2,3,4,5,6,7)</dd> 
<dt><b>-n</b></dt> 
<dd>NOAA AVHRR (2 input bands:1,2)</dd> 
<dt><b>-l</b></dt> 
<dd>Landsat 5+7 (6 input bands:1,2,3,4,5,7)</dd> 
<dt><b>-8</b></dt> 
<dd>Landsat 8 (7 input bands:1,2,3,4,5,6,7)</dd> 
<dt><b>-a</b></dt> 
<dd>ASTER (6 input bands:1,3,5,6,8,9)</dd> 
<dt><b>-c</b></dt> 
<dd>Aggressive mode (Landsat) <br/> Albedo dry run to calculate some water to beach/sand/desert stretching, a kind of simple atmospheric correction</dd> 
<dt><b>-d</b></dt> 
<dd>Soft mode (MODIS) <br/> Albedo dry run to calculate some water to beach/sand/desert stretching, a kind of simple atmospheric correction</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.albedo</i> calculates the albedo, that is the Shortwave surface reflectance in the range of 0.3-3 micro-meters. It takes as input individual bands of surface reflectance originating from MODIS, AVHRR, Landsat or Aster satellite sensors and calculates the albedo for those. This is a precursor to <i>r.sun</i> and any energy-balance processing.</p> <h2>NOTES</h2>
<p>It uses for Landsat 8 the weighted average reflectance (temporary solution until an algorithm is found).</p>
<p>It assumes MODIS product surface reflectance in [0;10000].</p> <h2>EXAMPLE</h2>
<p>The following example creates the raster map &quot;albedo_lsat7_1987&quot; from the LANDSAT-TM5 bands in the North Carolina dataset: <br/>
</p>
<pre>g.region raster=lsat5_1987_10 -p
i.albedo -l input=lsat5_1987_10,lsat5_1987_20,lsat5_1987_30,lsat5_1987_40,lsat5_1987_50,lsat5_1987_70 output=albedo_lsat7_1987
</pre>
<p><i>Figure: Resulting albedo map from LANDSAT 5</i></p>
<p>The following example creates the raster map &quot;albedo_lsat7_2000&quot; from the LANDSAT-TM7 bands in the North Carolina dataset: <br/>
</p>
<pre>g.region raster=lsat7_2000_10 -p
i.albedo -l input=lsat7_2000_10,lsat7_2000_20,lsat7_2000_30,lsat7_2000_40,lsat7_2000_50,lsat7_2000_70 output=albedo_lsat7_2000
</pre>
<p><i>Figure: Resulting albedo map from LANDSAT 7</i></p> <h2>TODO</h2>
<p>Maybe change input requirement of MODIS to [0.0-1.0]?</p> <h2>REFERENCES</h2>
<p>For a 2 band determination of the Aster BB Albedo see the following:</p>
<p>Salleh and Chan, 2014. Land Surface Albedo Determination: Remote Sensing and Statistical Validation. in proceedings of FIG 2014 (PDF)</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.sun,</i> <i>i.vi</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin</p> <h2>SOURCE CODE</h2>
<p>Available at: i.albedo source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

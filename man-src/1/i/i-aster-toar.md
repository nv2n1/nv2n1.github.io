---
title: "i.aster.toar(1)"
name: "i-aster-toar"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-aster-toar/"
description: "i.aster.toar – Calculates Top of Atmosphere Radiance/Reflectance/Brightness Temperature from ASTER DN."
---

<p><i></i><b>i.aster.toar</b> - Calculates Top of Atmosphere Radiance/Reflectance/Brightness Temperature from ASTER DN.</p> <h2>KEYWORDS</h2>
<p>imagery, radiometric conversion, radiance, reflectance, brightness temperature, satellite, ASTER</p> <h2>SYNOPSIS</h2>
<p>i.aster.toar i.aster.toar --help i.aster.toar [-rabcde] input=name[,name,...] dayofyear=float sun_elevation=float output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Output is radiance (W/m2)</dd> 
<dt><b>-a</b></dt> 
<dd>VNIR is High Gain</dd> 
<dt><b>-b</b></dt> 
<dd>SWIR is High Gain</dd> 
<dt><b>-c</b></dt> 
<dd>VNIR is Low Gain 1</dd> 
<dt><b>-d</b></dt> 
<dd>SWIR is Low Gain 1</dd> 
<dt><b>-e</b></dt> 
<dd>SWIR is Low Gain 2</dd> 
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
<dd>Names of ASTER DN layers (15 layers)</dd> 
<dt><b>dayofyear</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Day of Year of satellite overpass [0-366]</dd> 
<dt><b>sun_elevation</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Sun elevation angle (degrees, &lt; 90.0)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Base name of the output layers (will add .x)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.aster.toar</i> calculates the Top Of Atmosphere (TOA) reflectance for Terra-ASTER L1B in the visible, NIR and SWIR bands (9+1 bands) and brightness temperature for the TIR bands (5 bands), all from L1B DN values. It is useful to apply after import of original ASTER imagery that is generally in standard DN values range.</p>
<p>The order of input bands is</p> <ul> <li>VNIR: 1,2,3N,3B</li> <li>SWIR: 4,5,6,7,8,9</li> <li>TIR: 10,11,12,13,14</li>
</ul><p>in one comma-separated list.</p><h2>NOTES</h2>
<p>Internally, a gain code is defined to modify gains according to spectral bands following the GeoSystems GmbH ATCOR Ver. 2.0 Calibration Files. The function is defined in gain_aster.c file. <br/>
</p>
<pre>/*Gain Code*/
    /*0 - High (Not Applicable for band 10-14: TIR)*/
    /*1 - Normal*/
    /*2 - Low 1(Not Applicable for band 10-14: TIR)*/
    /*3 - Low 2(Not Applicable for Band 1-3N/B and 10-14)*/
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>i.landsat.toar,</i> <i>r.in.aster</i> <i></i></p>
<p>ASTER sensor data download: ASTER: Advanced Spaceborne Thermal Emission and Reflection Radiometer</p> <h2>AUTHOR</h2>
<p>Yann Chemin, CSU, Australia</p> <h2>SOURCE CODE</h2>
<p>Available at: i.aster.toar source code (history)</p>
<p>Latest change: Saturday May 31 03:33:38 2025 in commit: 193579448e84c26e98f04e97918b6c61d5a2adff</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

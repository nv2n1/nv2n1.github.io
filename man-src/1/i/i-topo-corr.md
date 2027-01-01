---
title: "i.topo.corr(1)"
name: "i-topo-corr"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-topo-corr/"
description: "i.topo.corr – Computes topographic correction of reflectance."
---

<p><i></i><b>i.topo.corr</b> - Computes topographic correction of reflectance.</p> <h2>KEYWORDS</h2>
<p>imagery, terrain, topographic correction</p> <h2>SYNOPSIS</h2>
<p>i.topo.corr i.topo.corr --help i.topo.corr [-is] [input=name[,name,...]] output=name basemap=name zenith=float [azimuth=float] [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Output sun illumination terrain model</dd> 
<dt><b>-s</b></dt> 
<dd>Scale output to input and copy color rules</dd> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of reflectance raster maps to be corrected topographically</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name (flag -i) or prefix for output raster maps</dd> 
<dt><b>basemap</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input base raster map (elevation or illumination)</dd> 
<dt><b>zenith</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Solar zenith in degrees</dd> 
<dt><b>azimuth</b>=<i>float</i></dt> 
<dd>Solar azimuth in degrees (only if flag -i)</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Topographic correction method <br/> Options: <i>cosine, minnaert, c-factor, percent</i> <br/> Default: <i>c-factor</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.topo.corr</i> is used to topographically correct reflectance from imagery files, e.g. obtained with <i>i.landsat.toar</i>, using a sun illumination terrain model. This illumination model represents the cosine of the incident angle <i>i</i>, i.e. the angle between the normal to the ground and the sun rays.</p>
<p>Note: If needed, the sun position can be calculated for a given date and time with <i>r.sunmask</i>. <br/> Figure showing terrain and solar angles</p>
<p>Using the <b>-i</b> flag and given an elevation basemap (metric), <i>i.topo.corr</i> creates a simple illumination model using the formula:</p> <dl> 
<dt>•</dt> 
<dd>cos_i = cos(s) * cos(z) + sin(s) * sin(z) * cos(a - o)</dd>
</dl><p>where,</p><ul> <li><i>i</i> is the incident angle to be calculated,</li> <li><i>s</i> is the terrain slope angle (from <i>r.slope.aspect</i>),</li> <li><i>z</i> is the solar zenith angle (i.e., 90° - solar horizon angle from <i>r.sunmask</i>),</li> <li><i>a</i> the solar azimuth angle (from <i>r.sunmask</i>),</li> <li><i>o</i> the terrain aspect angle (from <i>r.slope.aspect</i>).</li>
</ul> <p>For each band file, the corrected reflectance (ref_c) is calculate from the original reflectance (ref_o) using one of the four offered methods (one lambertian and two non-lambertian).</p> <h3>Method: cosine</h3> <dl> 
<dt>•</dt> 
<dd>ref_c = ref_o * cos_z / cos_i</dd>
</dl> <h3>Method: minnaert</h3> <dl> 
<dt>•</dt> 
<dd>ref_c = ref_o * (cos_z / cos_i) ^k</dd>
</dl> <p>where, <i>k</i> is obtained by linear regression of <br/> ln(ref_o) = ln(ref_c) - k ln(cos_i/cos_z)</p> <h3>Method: c-factor</h3> <dl> 
<dt>•</dt> 
<dd>ref_c = ref_o * (cos_z + c)/ (cos_i + c)</dd>
</dl> <p>where, <i>c</i> is a/m from ref_o = a + m * cos_i</p> <h3>Method: percent</h3>
<p>We can use cos_i to estimate the percent of solar incidence on the surface, then the transformation (cos_i + 1)/2 varied from 0 (surface in the side in opposition to the sun: infinite correction) to 1 (direct exhibition to the sun: no correction) and the corrected reflectance can be calculated as</p> <dl> 
<dt>•</dt> 
<dd>ref_c = ref_o * 2 / (cos_i + 1)</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt><b>1</b></dt> 
<dd>The illumination model (cos_i) with flag -i uses the actual region as limits and the resolution of the elevation map.</dd> 
<dt><b>2</b></dt> 
<dd>The topographic correction use the full reflectance file (null remain null) and its resolution.</dd> 
<dt><b>3</b></dt> 
<dd>The elevation map to calculate the illumination model should be metric.</dd>
</dl> <h2>EXAMPLES</h2>
<p>First, make a illumination model from the elevation map (here, SRTM). Then make perform the topographic correction of e.g. the bands toar.5, toar.4 and toar.3 with output as tcor.toar.5, tcor.toar.4, and tcor.toar.3 using c-factor (= c-correction) method:</p>

<pre># first pass: create illumination model
i.topo.corr -i base=SRTM zenith=33.3631 azimuth=59.8897 output=SRTM.illumination
# second pass: apply illumination model
i.topo.corr base=SRTM.illumination input=toar.5,toar.4,toar.3 output=tcor \
  zenith=33.3631 method=c-factor
</pre> <h2>REFERENCES</h2> <ul> <li>Law K.H. and Nichol J, 2004. Topographic Correction For Differential Illumination Effects On Ikonos Satellite Imagery. International Archives of Photogrammetry Remote Sensing and Spatial Information, pp. 641-646.</li> <li>Meyer, P. and Itten, K.I. and Kellenberger, KJ and Sandmeier, S. and Sandmeier, R., 1993. Radiometric corrections of topographically induced effects on Landsat TM data in alpine terrain. Photogrammetric Engineering and Remote Sensing 48(17).</li> <li>Riaño, D. and Chuvieco, E. and Salas, J. and Aguado, I., 2003. Assessment of Different Topographic Corrections in Landsat-TM Data for Mapping Vegetation Types. IEEE Transactions On Geoscience And Remote Sensing, Vol. 41, No. 5</li> <li>Twele A. and Erasmi S, 2005. Evaluating topographic correction algorithms for improved land cover discrimination in mountainous areas of Central Sulawesi. Göttinger Geographische Abhandlungen, vol. 113.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.landsat.toar,</i> <i>r.mapcalc,</i> <i>r.sun</i> <i>r.sunmask</i> <i></i></p> <h2>AUTHOR</h2>
<p>E. Jorge Tizado (ej.tizado unileon es) <br/> Dept. Biodiversity and Environmental Management, University of León, Spain</p>
<p>Figure derived from Neteler &amp; Mitasova, 2008.</p> <h2>SOURCE CODE</h2>
<p>Available at: i.topo.corr source code (history)</p>
<p>Latest change: Monday Aug 04 18:54:37 2025 in commit: b7a14bde28ebc06242f4910a5feebe094832581d</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

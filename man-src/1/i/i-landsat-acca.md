---
title: "i.landsat.acca(1)"
name: "i-landsat-acca"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-landsat-acca/"
description: "i.landsat.acca – Performs Landsat TM/ETM+ Automatic Cloud Cover Assessment (ACCA)."
---

<p><i></i><b>i.landsat.acca</b> - Performs Landsat TM/ETM+ Automatic Cloud Cover Assessment (ACCA).</p> <h2>KEYWORDS</h2>
<p>imagery, ACCA, cloud detection, satellite, Landsat</p> <h2>SYNOPSIS</h2>
<p>i.landsat.acca i.landsat.acca --help i.landsat.acca [-5fx2s] input=basename output=name [b56composite=float] [b45ratio=float] [histogram=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-5</b></dt> 
<dd>Data is Landsat-5 TM <br/> I.e. Thermal band is ’.6’ not ’.61’)</dd> 
<dt><b>-f</b></dt> 
<dd>Apply post-processing filter to remove small holes</dd> 
<dt><b>-x</b></dt> 
<dd>Always use cloud signature (step 14)</dd> 
<dt><b>-2</b></dt> 
<dd>Bypass second-pass processing, and merge warm (not ambiguous) and cold clouds</dd> 
<dt><b>-s</b></dt> 
<dd>Include a category for cloud shadows</dd> 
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
<dt><b>input</b>=<i>basename</i> <b>[required]</b></dt> 
<dd>Base name of input raster bands <br/> Example: ’B.’ for B.1, B.2, ...</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>b56composite</b>=<i>float</i></dt> 
<dd>B56composite (step 6) <br/> Default: <i>225.</i></dd> 
<dt><b>b45ratio</b>=<i>float</i></dt> 
<dd>B45ratio: Desert detection (step 10) <br/> Default: <i>1.</i></dd> 
<dt><b>histogram</b>=<i>integer</i></dt> 
<dd>Number of classes in the cloud temperature histogram <br/> Default: <i>100</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.landsat.acca</i> implements the <b>Automated Cloud-Cover</b> <b>Assessment</b> (ACCA) Algorithm from Irish (2000) with the constant values for pass filter one from Irish et al. (2006). To do this, it needs Landsat band numbers 2, 3, 4, 5, and 6 (or band 61 for Landsat-7 ETM+) which have already been processed from DN into reflectance and band-6 temperature with <i>i.landsat.toar</i>).</p>
<p>The ACCA algorithm gives good results over most of the planet with the exception of ice sheets because ACCA operates on the premise that clouds are colder than the land surface they cover. The algorithm was designed for Landsat-7 ETM+ but because reflectance is used it is also useful for Landsat-4/5 TM.</p> <h2>NOTES</h2>
<p><i>i.landsat.acca</i> works in the current region settings.</p> <h2>EXAMPLES</h2>
<p>Run the standard ACCA algorithm with filling of small cloud holes (the <b>-f</b> flag): With per-band reflectance raster maps named 226_62.toar.1, 226_62.toar.2, ... and LANDSAT-7 thermal band 226_62.toar.61, outputting to a new raster map named 226_62.acca: <br/>
</p>
<pre>i.landsat.toar sensor=7 gain=HHHLHLHHL date=2003-04-07 \
  product_date=2008-11-27 band_prefix=226_62 solar_elevation=49.51654
i.landsat.acca -f band_prefix=226_62.toar output=226_62.acca
</pre> <h2>REFERENCES</h2> <ul> <li>Irish R.R., Barker J.L., Goward S.N., and Arvidson T., 2006. Characterization of the Landsat-7 ETM+ Automated Cloud-Cover Assessment (ACCA) Algorithm. Photogrammetric Engineering and Remote Sensing vol. 72(10): 1179-1188.</li> <li>Irish, R.R., 2000. Landsat 7 Automatic Cloud Cover Assessment. In S.S. Shen and M.R. Descour (Eds.): Algorithms for Multispectral, Hyperspectral, and Ultraspectral Imagery VI. Proceedings of SPIE, 4049: 348-355.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.atcorr,</i> <i>i.landsat.toar</i> <i></i></p> <h2>AUTHOR</h2>
<p>E. Jorge Tizado (ej.tizado unileon es), Dept. Biodiversity and Environmental Management, University of León, Spain</p> <h2>SOURCE CODE</h2>
<p>Available at: i.landsat.acca source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

---
title: "i.pca(1)"
name: "i-pca"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-pca/"
description: "i.pca – Principal components analysis (PCA) for image processing."
---

<p><i></i><b>i.pca</b> - Principal components analysis (PCA) for image processing.</p> <h2>KEYWORDS</h2>
<p>imagery, transformation, PCA, principal components analysis</p> <h2>SYNOPSIS</h2>
<p>i.pca i.pca --help i.pca [-nf] input=name[,name,...] output=basename [rescale=min,max] [percent=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Normalize (center and scale) input maps <br/> Default: center only</dd> 
<dt><b>-f</b></dt> 
<dd>Output will be filtered input bands <br/> Apply inverse PCA after PCA</dd> 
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
<dd>Name of two or more input raster maps or imagery group</dd> 
<dt><b>output</b>=<i>basename</i> <b>[required]</b></dt> 
<dd>Name for output basename raster map(s) <br/> A numerical suffix will be added for each component map</dd> 
<dt><b>rescale</b>=<i>min,max</i></dt> 
<dd>Rescaling range for output maps <br/> For no rescaling use 0,0 <br/> Default: <i>0,255</i></dd> 
<dt><b>percent</b>=<i>integer</i></dt> 
<dd>Cumulative percent importance for filtering <br/> Options: <i>50-99</i> <br/> Default: <i>99</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.pca</i> is an image processing program based on the algorithm provided by Vali (1990), that processes n (n &gt;= 2) input raster map layers and produces n output raster map layers containing the principal components of the input data in decreasing order of variance (&quot;contrast&quot;). The output raster map layers are assigned names with .1, .2, ... .n suffixes. The numbers used as suffix correspond to percent importance with .1 being the scores of the principal component with the highest importance.</p>
<p>The current geographic region definition and raster mask settings are respected when reading the input raster map layers. When the rescale option is used, the output files are rescaled to fit the min,max range.</p>
<p>The order of the input bands does not matter for the output maps (PC scores), but does matter for the vectors (loadings), since each loading refers to a specific input band.</p>
<p>If the output is not rescaled (<i>rescale=0,0</i>, the output raster maps will be of type DCELL, otherwise the output raster maps will be of type CELL.</p>
<p>By default, the values of the input raster maps are centered for each map separately with <i>x - mean</i>. With <i>-n</i>, the input raster maps are normalized for each map separately with <i>(x - mean) / stddev</i>. Normalizing is highly recommended when the input raster maps have different units, e.g. represent different environmental parameters.</p>
<p>The <i>-f</i> flag, together with the <i>percent</i> option, can be used to remove noise from input bands. Input bands will be recalculated from a subset of the principal components (inverse PCA). The subset is selected by using only the most important (highest eigenvalue) principal components which explain together <i>percent</i> percent variance observed in the input bands.</p> <h2>NOTES</h2>
<p>Richards (1986) gives a good example of the application of principal components analysis (PCA) to a time series of LANDSAT images of a burned region in Australia.</p>
<p>Eigenvalue and eigenvector information is stored in the output maps’ history files. View with <i>r.info</i>.</p> <h2>EXAMPLE</h2>
<p>PCA calculation using Landsat7 imagery in the North Carolina sample dataset: <br/>
</p>
<pre>g.region raster=lsat7_2002_10 -p
i.pca in=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50,lsat7_2002_70 \
    out=lsat7_2002_pca
r.info -h lsat7_2002_pca.1
   Eigen values, (vectors), and [percent importance]:
   PC1   4334.35 ( 0.2824, 0.3342, 0.5092,-0.0087, 0.5264, 0.5217) [83.04%]
   PC2    588.31 ( 0.2541, 0.1885, 0.2923,-0.7428,-0.5110,-0.0403) [11.27%]
   PC3    239.22 ( 0.3801, 0.3819, 0.2681, 0.6238,-0.4000,-0.2980) [ 4.58%]
   PC4     32.85 ( 0.1752,-0.0191,-0.4053, 0.1593,-0.4435, 0.7632) [ 0.63%]
   PC5     20.73 (-0.6170,-0.2514, 0.6059, 0.1734,-0.3235, 0.2330) [ 0.40%]
   PC6      4.08 (-0.5475, 0.8021,-0.2282,-0.0607,-0.0208, 0.0252) [ 0.08%]
d.mon wx0
d.rast lsat7_2002_pca.1
# ...
d.rast lsat7_2002_pca.6
</pre>
<p>In this example, the first two PCAs (PCA1 and PCA2) already explain 94.31% of the variance in the six input channels.</p>
<p>Resulting PCA maps calculated from the Landsat7 imagery (NC, USA)</p> <h2>SEE ALSO</h2>
<p>Richards, John A., <b>Remote Sensing Digital Image Analysis</b>, Springer-Verlag, 1986.</p>
<p>Vali, Ali R., Personal communication, Space Research Center, University of Texas, Austin, 1990.</p>
<p><i></i> <i>i.cca,</i> <i>g.gui.iclass,</i> <i>i.fft,</i> <i>i.ifft,</i> <i>m.eigensystem,</i> <i>r.covar,</i> <i>r.mapcalc</i> <i></i></p>
<p><i></i> <i>Principal Components Analysis article</i> <i>(GRASS Wiki)</i> <i></i></p> <h2>AUTHORS</h2>
<p>David Satnik, GIS Laboratory</p>
<p>Major modifications for GRASS 4.1 were made by <br/> Olga Waupotitsch and Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p>
<p>Rewritten for GRASS 6.x and major modifications by <br/> Brad Douglas</p> <h2>SOURCE CODE</h2>
<p>Available at: i.pca source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

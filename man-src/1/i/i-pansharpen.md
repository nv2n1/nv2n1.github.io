---
title: "i.pansharpen(1)"
name: "i-pansharpen"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-pansharpen/"
description: "i.pansharpen – Image fusion algorithms to sharpen multispectral with high-res panchromatic channels"
---

<p><i></i><b>i.pansharpen</b> - Image fusion algorithms to sharpen multispectral with high-res panchromatic channels</p> <h2>KEYWORDS</h2>
<p>imagery, fusion, sharpen, Brovey, IHS, HIS, PCA</p> <h2>SYNOPSIS</h2>
<p>i.pansharpen i.pansharpen --help i.pansharpen [-slr] red=name green=name blue=name pan=name output=basename method=string bitdepth=integer [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Serial processing rather than parallel processing</dd> 
<dt><b>-l</b></dt> 
<dd>Rebalance blue channel for LANDSAT</dd> 
<dt><b>-r</b></dt> 
<dd>Rescale (stretch) the range of pixel values in each channel to the entire 0-255 8-bit range for processing (see notes)</dd> 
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
<dt><b>red</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;red&gt;</dd> 
<dt><b>green</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;green&gt;</dd> 
<dt><b>blue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for &lt;blue&gt;</dd> 
<dt><b>pan</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map to be used for high resolution panchromatic channel</dd> 
<dt><b>output</b>=<i>basename</i> <b>[required]</b></dt> 
<dd>Name for output basename raster map(s)</dd> 
<dt><b>method</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Method for pan sharpening <br/> Options: <i>brovey, ihs, pca</i> <br/> Default: <i>ihs</i></dd> 
<dt><b>bitdepth</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Bit depth of image (must be in range of 2-30) <br/> Options: <i>2-32</i> <br/> Default: <i>8</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.pansharpen</i> uses a high resolution panchromatic band from a multispectral image to sharpen 3 lower resolution bands. The 3 lower resolution bands can then be combined into an RGB color image at a higher (more detailed) resolution than is possible using the original 3 bands. For example, Landsat ETM has low resolution spectral bands 1 (blue), 2 (green), 3 (red), 4 (near IR), 5 (mid-IR), and 7 (mid-IR) at 30m resolution, and a high resolution panchromatic band 8 at 15m resolution. Pan sharpening allows bands 3-2-1 (or other combinations of 30m resolution bands like 4-3-2 or 5-4-2) to be combined into a 15m resolution color image.</p>
<p><i>i.pansharpen</i> offers a choice of three different ’pan sharpening’ algorithms: IHS, Brovey, and PCA.</p>
<p>For <i>IHS pan sharpening</i>, the original 3 lower resolution bands, selected as red, green and blue channels for creating an RGB composite image, are transformed into IHS (intensity, hue, and saturation) color space. The panchromatic band is then substituted for the intensity channel (I), combined with the original hue (H) and saturation (S) channels, and transformed back to RGB color space at the higher resolution of the panchromatic band. The algorithm for this can be represented as: RGB -&gt; IHS -&gt; [pan]HS -&gt; RGB.</p>
<p>With a <i>Brovey pan sharpening</i>, each of the 3 lower resolution bands and panchromatic band are combined using the following algorithm to calculate 3 new bands at the higher resolution (example for band 1): <br/>
</p>
<pre>                         band1
    new band1 = ----------------------- * panband
                 band1 + band2 + band3
</pre><p>In <i>PCA pan sharpening</i>, a principal component analysis is performed on the original 3 lower resolution bands to create 3 principal component images (PC1, PC2, and PC3) and their associated eigenvectors (EV), such that:
</p><pre>     band1  band2  band3
PC1: EV1-1  EV1-2  EV1-3
PC2: EV2-1  EV2-2  EV2-3
PC3: EV3-1  EV3-2  EV3-3
</pre><p>and
</p><pre>PC1 = EV1-1 * band1 + EV1-2 * band2 + EV1-3 * band3 - mean(bands 1,2,3)
</pre><p>An inverse PCA is then performed, substituting the panchromatic band for PC1. To do this, the eigenvectors matrix is inverted (in this case transposed), the PC images are multiplied by the eigenvectors with the panchromatic band substituted for PC1, and mean of each band is added to each transformed image band using the following algorithm (example for band 1):
</p><pre>band1 = pan * EV1-1 + PC2 * EV1-2 + PC3 * EV1-3 + mean(band1)
</pre><p>The assignment of the channels depends on the satellite. Examples of satellite imagery with high resolution panchromatic bands, and lower resolution spectral bands include Landsat 7 ETM, QuickBird, and SPOT.</p><h2>NOTES</h2>
<p>The module works for 2-bit to 30-bit images. All images are rescaled to 8-bit for processing. By default, the entire possible range for the selected bit depth is rescaled to 8-bit. For example, the range of 0-65535 for a 16-bit image is rescaled to 0-255). The ’r’ flag allows the range of pixel values actually present in an image rescaled to a full 8-bit range. For example, a 16 bit image might only have pixels that range from 70 to 35000; this range of 70-35000 would be rescaled to 0-255. This can give better visual distinction to features, especially when the range of actual values in an image only occupies a relatively limited portion of the possible range.</p>
<p>i.pansharpen temporarily changes the computational region to the high resolution of the panchromatic band during sharpening calculations, then restores the previous region settings. The current region coordinates (and null values) are respected. The high resolution panchromatic image is histogram matched to the band it is replaces prior to substitution (i.e., the intensity channel for IHS sharpening, the low res band selected for each color channel with Brovey sharpening, and the PC1 image for PCA sharpening).</p>
<p>By default, the command will attempt to employ parallel processing, using up to 3 cores simultaneously. The -s flag will disable parallel processing, but does use an optimized r.mapcalc expression to reduce disk I/O.</p>
<p>The three pan-sharpened output channels may be combined with <i>d.rgb</i> or <i>r.composite</i>. Colors may be optionally optimized with <i>i.colors.enhance</i>. While the resulting color image will be at the higher resolution in all cases, the 3 pan sharpening algorithms differ in terms of spectral response.</p> <h2>EXAMPLES</h2> <h3>Pan sharpening of LANDSAT ETM+ (Landsat 7)</h3>
<p>LANDSAT ETM+ (Landsat 7), North Carolina sample dataset, PCA method: <br/>
</p>
<pre># original at 28m
g.region raster=lsat7_2002_10 -p
d.mon wx0
d.rgb b=lsat7_2002_10 g=lsat7_2002_20 r=lsat7_2002_30
# i.pansharpen with PCA algorithm
i.pansharpen red=lsat7_2002_30 \
  green=lsat7_2002_20 blue=lsat7_2002_10 \
  pan=lsat7_2002_80 method=pca \
  output=lsat7_2002_15m_pca -l
# color enhance
i.colors.enhance blue=lsat7_2002_15m_pca_blue \
  green=lsat7_2002_15m_pca_green red=lsat7_2002_15m_pca_red
# display at 14.25m, IHS pansharpened
g.region raster=lsat7_2002_15m_pca_red -p
d.erase
d.rgb b=lsat7_2002_15m_pca_blue g=lsat7_2002_15m_pca_green r=lsat7_2002_15m_pca_red
</pre>
<p>LANDSAT ETM+ (Landsat 7), North Carolina sample dataset, IHS method: <br/>
</p>
<pre># original at 28m
g.region raster=lsat7_2002_10 -p
d.mon wx0
d.rgb b=lsat7_2002_10 g=lsat7_2002_20 r=lsat7_2002_30
# i.pansharpen with IHS algorithm
i.pansharpen red=lsat7_2002_30 \
  green=lsat7_2002_20 blue=lsat7_2002_10 \
  pan=lsat7_2002_80 method=ihs \
  output=lsat7_2002_15m_ihs -l
# color enhance
i.colors.enhance blue=lsat7_2002_15m_ihs_blue \
  green=lsat7_2002_15m_ihs_green red=lsat7_2002_15m_ihs_red
# display at 14.25m, IHS pansharpened
g.region raster=lsat7_2002_15m_ihs_red -p
d.erase
d.rgb b=lsat7_2002_15m_ihs_blue g=lsat7_2002_15m_ihs_green r=lsat7_2002_15m_ihs_red
# compare before/after (RGB support under &quot;Advanced&quot;):
g.gui.mapswipe
</pre> <h3>Pan sharpening comparison example</h3>
<p>Pan sharpening of a Landsat image from Boulder, Colorado, USA (LANDSAT ETM+ [Landsat 7] spectral bands 5,4,2, and pan band 8): <br/>
</p>
<pre># R, G, B composite at 30m
g.region raster=p034r032_7dt20010924_z13_20 -p
d.rgb b=p034r032_7dt20010924_z13_20 g=lp034r032_7dt20010924_z13_40
    r=p034r032_7dt20010924_z13_50
# i.pansharpen with IHS algorithm
i.pansharpen red=p034r032_7dt20010924_z13_50 green=p034r032_7dt20010924_z13_40
    blue=p034r032_7dt20010924_z13_20 pan=p034r032_7dp20010924_z13_80
    output=ihs321 method=ihs
# ... likewise with method=brovey and method=pca
# display at 15m
g.region raster=ihs542_blue -p
d.rgb b=ihs542_blue g=ihs542_green r=ihs542_red
</pre>
<p><b></b><i>Results:</i></p>

<table> <tr> <td>  <i>R, G, B composite of Landsat at 30m</i></td> <td> </td> <td>  <i>R, G, B composite of Brovey sharpened image at 15m</i></td> </tr> <tr> <td>  <i>R, G, B composite of IHS sharpened image at 15m</i></td> <td> </td> <td>  <i>R, G, B composite of PCA sharpened image at 15m&quot;</i></td> </tr>
</table><h2>REFERENCES</h2> <ul> <li>Original Brovey formula reference unknown, probably... <br/> Roller, N.E.G. and Cox, S., (1980). Comparison of Landsat MSS and merged MSS/RBV data for analysis of natural vegetation. Proc. of the 14th International Symposium on Remote Sensing of Environment, San Jose, Costa Rica, 23-30 April, pp. 1001-1007</li> <li>Amarsaikhan, D., Douglas, T. (2004). Data fusion and multisource image classification. International Journal of Remote Sensing, 25(17), 3529-3539.</li> <li>Behnia, P. (2005). Comparison between four methods for data fusion of ETM+ multispectral and pan images. Geo-spatial Information Science, 8(2), 98-103.</li> <li>Du, Q., Younan, N. H., King, R., Shah, V. P. (2007). On the Performance Evaluation of Pan-Sharpening Techniques. Geoscience and Remote Sensing Letters, IEEE, 4(4), 518-522.</li> <li>Karathanassi, V., Kolokousis, P., Ioannidou, S. (2007). A comparison study on fusion methods using evaluation indicators. International Journal of Remote Sensing, 28(10), 2309-2341.</li> <li>Neteler, M, D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C. Furlanello (2005). An integrated toolbox for image registration, fusion and classification. International Journal of Geoinformatics, 1(1):51-61 (PDF)</li> <li>Pohl, C, and J.L van Genderen (1998). Multisensor image fusion in remote sensing: concepts, methods and application. Int. J. of Rem. Sens., 19, 823-854.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.his.rgb,</i> <i>i.rgb.his,</i> <i>i.pca,</i> <i>d.rgb,</i> <i>r.composite</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Barton (Arizona State University, USA) <br/> with contributions from Markus Neteler (ITC-irst, Italy); Glynn Clements; Luca Delucchi (Fondazione E. Mach, Italy); Markus Metz; and Hamish Bowman.</p> <h2>SOURCE CODE</h2>
<p>Available at: i.pansharpen source code (history)</p>
<p>Latest change: Monday May 19 11:52:48 2025 in commit: 01f1bb44b9df33803e83b9e3c52a28102000f6d8</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

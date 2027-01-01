---
title: "i.vi(1)"
name: "i-vi"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-vi/"
description: "i.vi – Calculates different types of vegetation indices. Uses red and nir bands mostly, and some indices require additional bands."
---

<p><i></i><b>i.vi</b> - Calculates different types of vegetation indices. <br/> Uses red and nir bands mostly, and some indices require additional bands.</p> <h2>KEYWORDS</h2>
<p>imagery, vegetation index, biophysical parameters, NDVI</p> <h2>SYNOPSIS</h2>
<p>i.vi i.vi --help i.vi output=name viname=type [red=name] [nir=name] [green=name] [blue=name] [band5=name] [band7=name] [soil_line_slope=float] [soil_line_intercept=float] [soil_noise_reduction=float] [storage_bit=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>viname</b>=<i>type</i> <b>[required]</b></dt> 
<dd>Type of vegetation index <br/> Options: <i>arvi, ci, dvi, evi, evi2, gvi, gari, gemi, ipvi, msavi, msavi2, ndvi, ndwi, pvi, savi, sr, vari, wdvi</i> <br/> Default: <i>ndvi</i> <br/> <b>arvi</b>: Atmospherically Resistant Vegetation Index <br/> <b>ci</b>: Crust Index <br/> <b>dvi</b>: Difference Vegetation Index <br/> <b>evi</b>: Enhanced Vegetation Index <br/> <b>evi2</b>: Enhanced Vegetation Index 2 <br/> <b>gvi</b>: Green Vegetation Index <br/> <b>gari</b>: Green Atmospherically Resistant Vegetation Index <br/> <b>gemi</b>: Global Environmental Monitoring Index <br/> <b>ipvi</b>: Infrared Percentage Vegetation Index <br/> <b>msavi</b>: Modified Soil Adjusted Vegetation Index <br/> <b>msavi2</b>: second Modified Soil Adjusted Vegetation Index <br/> <b>ndvi</b>: Normalized Difference Vegetation Index <br/> <b>ndwi</b>: Normalized Difference Water Index <br/> <b>pvi</b>: Perpendicular Vegetation Index <br/> <b>savi</b>: Soil Adjusted Vegetation Index <br/> <b>sr</b>: Simple Ratio <br/> <b>vari</b>: Visible Atmospherically Resistant Index <br/> <b>wdvi</b>: Weighted Difference Vegetation Index</dd> 
<dt><b>red</b>=<i>name</i></dt> 
<dd>Name of input red channel surface reflectance map <br/> Range: [0.0;1.0]</dd> 
<dt><b>nir</b>=<i>name</i></dt> 
<dd>Name of input nir channel surface reflectance map <br/> Range: [0.0;1.0]</dd> 
<dt><b>green</b>=<i>name</i></dt> 
<dd>Name of input green channel surface reflectance map <br/> Range: [0.0;1.0]</dd> 
<dt><b>blue</b>=<i>name</i></dt> 
<dd>Name of input blue channel surface reflectance map <br/> Range: [0.0;1.0]</dd> 
<dt><b>band5</b>=<i>name</i></dt> 
<dd>Name of input 5th channel surface reflectance map <br/> Range: [0.0;1.0]</dd> 
<dt><b>band7</b>=<i>name</i></dt> 
<dd>Name of input 7th channel surface reflectance map <br/> Range: [0.0;1.0]</dd> 
<dt><b>soil_line_slope</b>=<i>float</i></dt> 
<dd>Value of the slope of the soil line (MSAVI and PVI only)</dd> 
<dt><b>soil_line_intercept</b>=<i>float</i></dt> 
<dd>Value of the intercept of the soil line (MSAVI only)</dd> 
<dt><b>soil_noise_reduction</b>=<i>float</i></dt> 
<dd>Value of the factor of reduction of soil noise (MSAVI only)</dd> 
<dt><b>storage_bit</b>=<i>integer</i></dt> 
<dd>Maximum bits for digital numbers <br/> If data is in Digital Numbers (i.e. integer type), give the max bits (i.e. 8 for Landsat -&gt; [0-255]) <br/> Options: <i>7, 8, 10, 16</i> <br/> Default: <i>8</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.vi</i> calculates vegetation indices based on biophysical parameters.</p> <ul> <li>ARVI: Atmospherically Resistant Vegetation Index</li> <li>CI: Crust Index</li> <li>DVI: Difference Vegetation Index</li> <li>EVI: Enhanced Vegetation Index</li> <li>EVI2: Enhanced Vegetation Index 2</li> <li>GARI: Green atmospherically resistant vegetation index</li> <li>GEMI: Global Environmental Monitoring Index</li> <li>GVI: Green Vegetation Index</li> <li>IPVI: Infrared Percentage Vegetation Index</li> <li>MSAVI2: second Modified Soil Adjusted Vegetation Index</li> <li>MSAVI: Modified Soil Adjusted Vegetation Index</li> <li>NDVI: Normalized Difference Vegetation Index</li> <li>NDWI: Normalized Difference Water Index</li> <li>PVI: Perpendicular Vegetation Index</li> <li>RVI: ratio vegetation index</li> <li>SAVI: Soil Adjusted Vegetation Index</li> <li>SR: Simple Vegetation ratio</li> <li>WDVI: Weighted Difference Vegetation Index</li>
</ul> <h3>Background for users new to remote sensing</h3>
<p>Vegetation Indices are often considered the entry point of remote sensing for Earth land monitoring. They are suffering from their success, in terms that often people tend to harvest satellite images from online sources and use them directly in this module.</p>
<p>From Digital number to Radiance: <br/> Satellite imagery is commonly stored in Digital Number (DN) for storage purposes; e.g., Landsat5 data is stored in 8bit values (ranging from 0 to 255), other satellites maybe stored in 10 or 16 bits. If the data is provided in DN, this implies that this imagery is &quot;uncorrected&quot;. What this means is that the image is what the satellite sees at its position and altitude in space (stored in DN). This is not the signal at ground yet. We call this data at-satellite or at-sensor. Encoded in the 8bits (or more) is the amount of energy sensed by the sensor inside the satellite platform. This energy is called radiance-at-sensor. Generally, satellites image providers encode the radiance-at-sensor into 8bit (or more) through an affine transform equation (y=ax+b). In case of using Landsat imagery, look at the <i>i.landsat.toar</i> for an easy way to transform DN to radiance-at-sensor. If using Aster data, try the <i>i.aster.toar</i> module.</p>
<p>From Radiance to Reflectance: <br/> Finally, once having obtained the radiance at sensor values, still the atmosphere is between sensor and Earth’s surface. This fact needs to be corrected to account for the atmospheric interaction with the sun energy that the vegetation reflects back into space. This can be done in two ways for Landsat. The simple way is through <i>i.landsat.toar</i>, use e.g. the DOS correction. The more accurate way is by using <i>i.atcorr</i> (which works for many satellite sensors). Once the atmospheric correction has been applied to the satellite data, data vales are called surface reflectance. Surface reflectance is ranging from 0.0 to 1.0 theoretically (and absolutely). This level of data correction is the proper level of correction to use with <i>i.vi</i>.</p> <h3>Vegetation Indices</h3>
<p><b>ARVI: Atmospheric Resistant Vegetation Index</b></p>
<p>ARVI is resistant to atmospheric effects (in comparison to the NDVI) and is accomplished by a self correcting process for the atmospheric effect in the red channel, using the difference in the radiance between the blue and the red channels (Kaufman and Tanre 1996). <br/>
</p>
<pre>arvi( redchan, nirchan, bluechan )
ARVI = (nirchan - (2.0*redchan - bluechan)) /
       ( nirchan + (2.0*redchan - bluechan))
</pre><p><b>CI: Crust Index</b></p><p>Advantage is taken of a unique spectral feature of soil biogenic crust containing cyanobacteria. It has been shown that the special phycobilin pigment in cyanobacteria contributes in producing a relatively higher reflectance in the blue spectral region than the same type of substrate without the biogenic crust. The spectral crust index (CI) is based on the normalized difference between the RED and the BLUE spectral values (Karnieli, 1997, DOI: 10.1080/014311697218368). <br/>
</p>
<pre>ci ( bluechan, redchan )
CI = 1 - (redchan - bluechan) /
       (redchan + bluechan)
</pre>
<p><b>DVI: Difference Vegetation Index</b> <br/>
</p>
<pre>dvi( redchan, nirchan )
DVI = ( nirchan - redchan )
</pre>
<p><b>EVI: Enhanced Vegetation Index</b></p>
<p>The enhanced vegetation index (EVI) is an optimized index designed to enhance the vegetation signal with improved sensitivity in high biomass regions and improved vegetation monitoring through a de-coupling of the canopy background signal and a reduction in atmosphere influences (Huete A.R., Liu H.Q., Batchily K., van Leeuwen W. (1997). A comparison of vegetation indices global set of TM images for EOS-MODIS. Remote Sensing of Environment, 59:440-451). <br/>
</p>
<pre>evi( bluechan, redchan, nirchan )
EVI = 2.5 * ( nirchan - redchan ) /
      ( nirchan + 6.0 * redchan - 7.5 * bluechan + 1.0 )
</pre>
<p><b>EVI2: Enhanced Vegetation Index 2</b></p>
<p>A 2-band EVI (EVI2), without a blue band, which has the best similarity with the 3-band EVI, particularly when atmospheric effects are insignificant and data quality is good (Zhangyan Jiang ; Alfredo R. Huete ; Youngwook Kim and Kamel Didan 2-band enhanced vegetation index without a blue band and its application to AVHRR data. Proc. SPIE 6679, Remote Sensing and Modeling of Ecosystems for Sustainability IV, 667905 (october 09, 2007) doi:10.1117/12.734933). <br/>
</p>
<pre>evi2( redchan, nirchan )
EVI2 = 2.5 * ( nirchan - redchan ) /
       ( nirchan + 2.4 * redchan + 1.0 )
</pre>
<p><b>GARI: green atmospherically resistant vegetation index</b></p>
<p>The formula was actually defined: Gitelson, Anatoly A.; Kaufman, Yoram J.; Merzlyak, Mark N. (1996) Use of a green channel in remote sensing of global vegetation from EOS- MODIS, Remote Sensing of Environment 58 (3), 289-298. doi:10.1016/s0034-4257(96)00072-7 <br/>
</p>
<pre>gari( redchan, nirchan, bluechan, greenchan )
GARI = ( nirchan - (greenchan - (bluechan - redchan))) /
       ( nirchan + (greenchan - (bluechan - redchan)))
</pre>
<p><b>GEMI: Global Environmental Monitoring Index</b> <br/>
</p>
<pre>gemi( redchan, nirchan )
GEMI = (( (2*((nirchan * nirchan)-(redchan * redchan)) +
       1.5*nirchan+0.5*redchan) / (nirchan + redchan + 0.5)) *
       (1 - 0.25 * (2*((nirchan * nirchan)-(redchan * redchan)) +
       1.5*nirchan+0.5*redchan) / (nirchan + redchan + 0.5))) -
       ( (redchan - 0.125) / (1 - redchan))
</pre>
<p><b>GVI: Green Vegetation Index</b> <br/>
</p>
<pre>gvi( bluechan, greenchan, redchan, nirchan, chan5chan, chan7chan)
GVI = ( -0.2848 * bluechan - 0.2435 * greenchan -
      0.5436 * redchan + 0.7243 * nirchan + 0.0840 * chan5chan-
      0.1800 * chan7chan)
</pre>
<p><b>IPVI: Infrared Percentage Vegetation Index</b> <br/>
</p>
<pre>ipvi( redchan, nirchan )
IPVI = nirchan/(nirchan+redchan)
</pre>
<p><b>MSAVI2: second Modified Soil Adjusted Vegetation Index</b> <br/>
</p>
<pre>msavi2( redchan, nirchan )
MSAVI2 = (1/2)*(2*NIR+1-sqrt((2*NIR+1)^2-8*(NIR-red)))
</pre>
<p><b>MSAVI: Modified Soil Adjusted Vegetation Index</b> <br/>
</p>
<pre>msavi( redchan, nirchan )
MSAVI = s(NIR-s*red-a) / (a*NIR+red-a*s+X*(1+s*s))
</pre><p>where a is the soil line intercept, s is the soil line slope, and X 	is an adjustment factor which is set to minimize soil noise (0.08 in original papers).</p><p><b>NDVI: Normalized Difference Vegetation Index</b> <br/>
</p>
<pre>ndvi( redchan, nirchan )
Satellite specific band numbers ([NIR, Red]):
  MSS Bands        = [ 7,  5]
  TM1-5,7 Bands    = [ 4,  3]
  TM8 Bands        = [ 5,  4]
  Sentinel-2 Bands = [ 8,  4]
  AVHRR Bands      = [ 2,  1]
  SPOT XS Bands    = [ 3,  2]
  AVIRIS Bands     = [51, 29]
NDVI = (NIR - Red) / (NIR + Red)
</pre>
<p><b>NDWI: Normalized Difference Water Index</b> (after McFeeters, 1996)</p>
<p>This index is suitable to detect water bodies. <br/>
</p>
<pre>ndwi( greenchan, nirchan )
NDWI = (green - NIR) / (green + NIR)
</pre>
<p>The water content of leaves can be estimated with another NDWI (after Gao, 1996): <br/>
</p>
<pre>ndwi( greenchan, nirchan )
NDWI = (NIR - SWIR) / (NIR + SWIR)
</pre><p>This index is important for monitoring vegetation health (not implemented).</p><p><b>PVI: Perpendicular Vegetation Index</b> <br/>
</p>
<pre>pvi( redchan, nirchan, soil_line_slope )
PVI = sin(a)NIR-cos(a)red
</pre>
<p><b>SAVI: Soil Adjusted Vegetation Index</b> <br/>
</p>
<pre>savi( redchan, nirchan )
SAVI = ((1.0+0.5)*(nirchan - redchan)) / (nirchan + redchan +0.5)
</pre>
<p><b>SR: Simple Vegetation ratio</b> <br/>
</p>
<pre>sr( redchan, nirchan )
SR = (nirchan/redchan)
</pre>
<p><b>VARI: Visible Atmospherically Resistant Index</b> VARI was designed to introduce an atmospheric self-correction (Gitelson A.A., Kaufman Y.J., Stark R., Rundquist D., 2002. Novel algorithms for estimation of vegetation fraction Remote Sensing of Environment (80), pp76-87.) <br/>
</p>
<pre>vari = ( bluechan, greenchan, redchan )
VARI = (green - red ) / (green + red - blue)
</pre>
<p><b>WDVI: Weighted Difference Vegetation Index</b> <br/>
</p>
<pre>wdvi( redchan, nirchan, soil_line_weight )
WDVI = nirchan - a * redchan
if(soil_weight_line == None):
   a = 1.0   #slope of soil line
</pre> <h2>EXAMPLES</h2> <h3>Calculation of DVI</h3>
<p>The calculation of DVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.1 -p
i.vi blue=band.1 red=band.3 nir=band.4 viname=dvi output=dvi
r.univar -e dvi
</pre> <h3>Calculation of EVI</h3>
<p>The calculation of EVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.1 -p
i.vi blue=band.1 red=band.3 nir=band.4 viname=evi output=evi
r.univar -e evi
</pre> <h3>Calculation of EVI2</h3>
<p>The calculation of EVI2 from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 viname=evi2 output=evi2
r.univar -e evi2
</pre> <h3>Calculation of GARI</h3>
<p>The calculation of GARI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.1 -p
i.vi blue=band.1 green=band.2 red=band.3 nir=band.4 viname=gari output=gari
r.univar -e gari
</pre> <h3>Calculation of GEMI</h3>
<p>The calculation of GEMI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 viname=gemi output=gemi
r.univar -e gemi
</pre> <h3>Calculation of GVI</h3>
<p>The calculation of GVI (Green Vegetation Index - Tasseled Cap) from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
# assuming Landsat-7
i.vi blue=band.1 green=band.2 red=band.3 nir=band.4 band5=band.5 band7=band.7 viname=gvi output=gvi
r.univar -e gvi
</pre> <h3>Calculation of IPVI</h3>
<p>The calculation of IPVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 viname=ipvi output=ipvi
r.univar -e ipvi
</pre> <h3>Calculation of MSAVI</h3>
<p>The calculation of MSAVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 viname=msavi output=msavi
r.univar -e msavi
</pre> <h3>Calculation of NDVI</h3>
<p>The calculation of NDVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 viname=ndvi output=ndvi
r.univar -e ndvi
</pre> <h3>Calculation of NDWI</h3>
<p>The calculation of NDWI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.2 -p
i.vi green=band.2 nir=band.4 viname=ndwi output=ndwi
r.colors ndwi color=byg -n
r.univar -e ndwi
</pre> <h3>Calculation of PVI</h3>
<p>The calculation of PVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 soil_line_slope=0.45 viname=pvi output=pvi
r.univar -e pvi
</pre> <h3>Calculation of SAVI</h3>
<p>The calculation of SAVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 viname=savi output=savi
r.univar -e savi
</pre> <h3>Calculation of SR</h3>
<p>The calculation of SR from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi red=band.3 nir=band.4 viname=sr output=sr
r.univar -e sr
</pre> <h3>Calculation of VARI</h3>
<p>The calculation of VARI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=band.3 -p
i.vi blue=band.2 green=band.3 red=band.4 viname=vari output=vari
r.univar -e vari
</pre> <h3>Landsat TM7 example</h3>
<p>The following examples are based on a LANDSAT TM7 scene included in the North Carolina sample dataset.</p> <h3>Preparation: DN to reflectance</h3>
<p>As a first step, the original DN (digital number) pixel values must be converted to reflectance using <i>i.landsat.toar</i>. To do so, we make a copy (or rename the channels) to match <i>i.landsat.toar</i>’s input scheme:</p>

<pre>g.copy raster=lsat7_2002_10,lsat7_2002.1
g.copy raster=lsat7_2002_20,lsat7_2002.2
g.copy raster=lsat7_2002_30,lsat7_2002.3
g.copy raster=lsat7_2002_40,lsat7_2002.4
g.copy raster=lsat7_2002_50,lsat7_2002.5
g.copy raster=lsat7_2002_61,lsat7_2002.61
g.copy raster=lsat7_2002_62,lsat7_2002.62
g.copy raster=lsat7_2002_70,lsat7_2002.7
g.copy raster=lsat7_2002_80,lsat7_2002.8
</pre>
<p>Calculation of reflectance values from DN using DOS1 (metadata obtained from p016r035_7x20020524.met.gz):</p>

<pre>i.landsat.toar input=lsat7_2002. output=lsat7_2002_toar. sensor=tm7 \
  method=dos1 date=2002-05-24 sun_elevation=64.7730999 \
  product_date=2004-02-12 gain=HHHLHLHHL
</pre><p>The resulting Landsat channels are names lsat7_2002_toar.1 .. lsat7_2002_toar.8.</p><h3>Calculation of NDVI</h3>
<p>The calculation of NDVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=lsat7_2002_toar.3 -p
i.vi red=lsat7_2002_toar.3 nir=lsat7_2002_toar.4 viname=ndvi \
     output=lsat7_2002.ndvi
r.colors lsat7_2002.ndvi color=ndvi
d.mon wx0
d.rast.leg lsat7_2002.ndvi
</pre><p>North Carolina dataset: NDVI</p> <h3>Calculation of ARVI</h3>
<p>The calculation of ARVI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=lsat7_2002_toar.3 -p
i.vi blue=lsat7_2002_toar.1 red=lsat7_2002_toar.3 nir=lsat7_2002_toar.4 \
     viname=arvi output=lsat7_2002.arvi
d.mon wx0
d.rast.leg lsat7_2002.arvi
</pre><p>North Carolina dataset: ARVI</p> <h3>Calculation of GARI</h3>
<p>The calculation of GARI from the reflectance values is done as follows: <br/>
</p>
<pre>g.region raster=lsat7_2002_toar.3 -p
i.vi blue=lsat7_2002_toar.1 green=lsat7_2002_toar.2 red=lsat7_2002_toar.3 \
     nir=lsat7_2002_toar.4 viname=gari output=lsat7_2002.gari
d.mon wx0
d.rast.leg lsat7_2002.gari
</pre><p>North Carolina dataset: GARI</p> <h2>NOTES</h2>
<p>Originally from kepler.gps.caltech.edu (FAQ):</p>
<p>A FAQ on Vegetation in Remote Sensing <br/> Written by Terrill W. Ray, Div. of Geological and Planetary Sciences, California Institute of Technology, email: terrill@mars1.gps.caltech.edu</p>
<p>Snail Mail: Terrill Ray <br/> Division of Geological and Planetary Sciences <br/> Caltech, Mail Code 170-25 <br/> Pasadena, CA 91125</p> <h2>REFERENCES</h2>
<p>AVHRR, Landsat TM5:</p> <ul> <li>Bastiaanssen, W.G.M., 1995. Regionalization of surface flux densities and moisture indicators in composite terrain; a remote sensing approach under clear skies in mediterranean climates. PhD thesis, Wageningen Agricultural Univ., The Netherland, 271 pp. (PDF)</li> <li>Index DataBase: List of available Indices</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.albedo,</i> <i>i.aster.toar,</i> <i>i.landsat.toar,</i> <i>i.atcorr,</i> <i>i.tasscap</i> <i></i></p> <h2>AUTHORS</h2>
<p>Baburao Kamble, Asian Institute of Technology, Thailand <br/> Yann Chemin, Asian Institute of Technology, Thailand</p> <h2>SOURCE CODE</h2>
<p>Available at: i.vi source code (history)</p>
<p>Latest change: Saturday Feb 15 00:20:39 2025 in commit: ea58114c806f4f003104995f3d1798d8e7aceb8a</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

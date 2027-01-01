---
title: "i.landsat.toar(1)"
name: "i-landsat-toar"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-landsat-toar/"
description: "i.landsat.toar – Calculates top-of-atmosphere radiance or reflectance and temperature for Landsat MSS/TM/ETM+/OLI"
---

<p><i></i><b>i.landsat.toar</b> - Calculates top-of-atmosphere radiance or reflectance and temperature for Landsat MSS/TM/ETM+/OLI</p> <h2>KEYWORDS</h2>
<p>imagery, radiometric conversion, radiance, reflectance, brightness temperature, atmospheric correction, satellite, Landsat</p> <h2>SYNOPSIS</h2>
<p>i.landsat.toar i.landsat.toar --help i.landsat.toar [-rnp] input=basename output=basename [metfile=name] [sensor=string] [method=string] [date=yyyy-mm-dd] [sun_elevation=float] [product_date=yyyy-mm-dd] [gain=string] [percent=float] [pixel=integer] [rayleigh=float] [lsatmet=string[,string,...]] [scale=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Output at-sensor radiance instead of reflectance for all bands</dd> 
<dt><b>-n</b></dt> 
<dd>Input raster maps use as extension the number of the band instead the code</dd> 
<dt><b>-p</b></dt> 
<dd>Print output metadata info</dd> 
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
<dt><b>output</b>=<i>basename</i> <b>[required]</b></dt> 
<dd>Prefix for output raster maps <br/> Example: ’B.toar.’ generates B.toar.1, B.toar.2, ...</dd> 
<dt><b>metfile</b>=<i>name</i></dt> 
<dd>Name of Landsat metadata file (.met or MTL.txt)</dd> 
<dt><b>sensor</b>=<i>string</i></dt> 
<dd>Spacecraft sensor <br/> Required only if ’metfile’ not given (recommended for sanity) <br/> Options: <i>mss1, mss2, mss3, mss4, mss5, tm4, tm5, tm7, oli8</i> <br/> <b>mss1</b>: Landsat-1 MSS <br/> <b>mss2</b>: Landsat-2 MSS <br/> <b>mss3</b>: Landsat-3 MSS <br/> <b>mss4</b>: Landsat-4 MSS <br/> <b>mss5</b>: Landsat-5 MSS <br/> <b>tm4</b>: Landsat-4 TM <br/> <b>tm5</b>: Landsat-5 TM <br/> <b>tm7</b>: Landsat-7 ETM+ <br/> <b>oli8</b>: Landsat_8 OLI/TIRS</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Atmospheric correction method <br/> Options: <i>uncorrected, dos1, dos2, dos2b, dos3, dos4</i> <br/> Default: <i>uncorrected</i></dd> 
<dt><b>date</b>=<i>yyyy-mm-dd</i></dt> 
<dd>Image acquisition date (yyyy-mm-dd) <br/> Required only if ’metfile’ not given</dd> 
<dt><b>sun_elevation</b>=<i>float</i></dt> 
<dd>Sun elevation in degrees <br/> Required only if ’metfile’ not given</dd> 
<dt><b>product_date</b>=<i>yyyy-mm-dd</i></dt> 
<dd>Image creation date (yyyy-mm-dd) <br/> Required only if ’metfile’ not given</dd> 
<dt><b>gain</b>=<i>string</i></dt> 
<dd>Gain (H/L) of all Landsat ETM+ bands (1-5,61,62,7,8) <br/> Required only if ’metfile’ not given</dd> 
<dt><b>percent</b>=<i>float</i></dt> 
<dd>Percent of solar radiance in path radiance <br/> Required only if ’method’ is any DOS <br/> Default: <i>0.01</i></dd> 
<dt><b>pixel</b>=<i>integer</i></dt> 
<dd>Minimum pixels to consider digital number as dark object <br/> Required only if ’method’ is any DOS <br/> Default: <i>1000</i></dd> 
<dt><b>rayleigh</b>=<i>float</i></dt> 
<dd>Rayleigh atmosphere (diffuse sky irradiance) <br/> Required only if ’method’ is DOS3 <br/> Default: <i>0.0</i></dd> 
<dt><b>lsatmet</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>return value stored for a given metadata <br/> Required only if ’metfile’ and -p given <br/> Options: <i>number, creation, date, sun_elev, sensor, bands, sunaz, time</i> <br/> <b>number</b>: Landsat Number <br/> <b>creation</b>: Creation timestamp <br/> <b>date</b>: Date <br/> <b>sun_elev</b>: Sun Elevation <br/> <b>sensor</b>: Sensor <br/> <b>bands</b>: Bands count <br/> <b>sunaz</b>: Sun Azimuth Angle <br/> <b>time</b>: Time</dd> 
<dt><b>scale</b>=<i>float</i></dt> 
<dd>Scale factor for output <br/> Default: <i>1.0</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.landsat.toar</i> is used to transform the calibrated digital number of Landsat imagery products to top-of-atmosphere radiance or top-of-atmosphere reflectance and temperature (band 6 of the sensors TM and ETM+). Optionally, it can be used to calculate the at-surface radiance or reflectance with atmospheric correction (DOS method).</p>
<p>Usually, to do so the production date, the acquisition date, and the solar elevation are needed. Moreover, for Landsat-7 ETM+ it is also needed the gain (high or low) of the nine respective bands.</p>
<p>Optionally (recommended), the data can be read from metadata file (.met or MTL.txt) for all Landsat MSS, TM, ETM+ and OLI/TIRS. However, if the solar elevation is given the value of the metadata file is overwritten. This is necessary when the data in the .met file is incorrect or not accurate. Also, if acquisition or production dates are not found in the metadata file then the command line values are used.</p>
<p><b>Attention</b>: Any null value or smaller than QCALmin in the input raster is set to null in the output raster and it is not included in the equations.</p>
<p><b>Attention</b>: This module does <b>not</b> respect the current region settings, in order to have the largest possible sample of pixels from where to get the darkest one of the scene and perform the DOS correction. To limit the results to a custom region, the user is advised to clip the results (with r.clip, for instance) or to define the region first, import the images with region cropping, and then running the module.</p> <h2>Uncorrected at-sensor values (method=uncorrected, default)</h2>
<p>The standard geometric and radiometric corrections result in a calibrated digital number (QCAL = DN) images. To further standardize the impact of illumination geometry, the QCAL images are first converted first to at-sensor radiance and then to at-sensor reflectance. The thermal band is first converted from QCAL to at-sensor radiance, and then to effective at-sensor temperature in Kelvin degrees.</p>
<p>Radiometric calibration converts QCAL to <b>at-sensor radiance</b>, a radiometric quantity measured in W/(m² * sr * µm) using the equations:</p> <ul> <li>gain = (Lmax - Lmin) / (QCALmax - QCALmin)</li> <li>bias = Lmin - gain * QCALmin</li> <li>radiance = gain * QCAL + bias</li>
</ul><p>where, <i>Lmax</i> and <i>Lmin</i> are the calibration constants, and <i>QCALmax</i> and <i>QCALmin</i> are the highest and the lowest points of the range of rescaled radiance in QCAL.</p><p>Then, to calculate <b>at-sensor reflectance</b> the equations are:</p> <ul> <li>sun_radiance = [Esun * sin(e)] / (PI * d^2)</li> <li>reflectance = radiance / sun_radiance</li>
</ul><p>where, <i>d</i> is the earth-sun distance in astronomical units, <i>e</i> is the solar elevation angle, and <i>Esun</i> is the mean solar exoatmospheric irradiance in W/(m² * µm).</p><h2>Simplified at-surface values (method=dos[1-4])</h2>
<p>Atmospheric correction and reflectance calibration remove the path radiance, i.e. the stray light from the atmosphere, and the spectral effect of solar illumination. To output these simple <b>at-surface</b> <b>radiance</b> and <b>at-surface reflectance</b>, the equations are (not for thermal bands):</p> <ul> <li>sun_radiance = TAUv * [Esun * sin(e) * TAUz + Esky] / (PI * d^2)</li> <li>radiance_path = radiance_dark - percent * sun_radiance</li> <li>radiance = (at-sensor_radiance - radiance_path)</li> <li>reflectance = radiance / sun_radiance</li>
</ul><p>where, <i>percent</i> is a value between 0.0 and 1.0 (usually 0.01), <i>Esky</i> is the diffuse sky irradiance, <i>TAUz</i> is the atmospheric transmittance along the path from the sun to the ground surface, and <i>TAUv</i> is the atmospheric transmittance along the path from the ground surface to the sensor. <i>radiance_dark</i> is the at-sensor radiance calculated from the darkest object, i.e. DN with a least ’dark_parameter’ (usually 1000) pixels for the entire image. The values are,</p><ul> <li>DOS1: TAUv = 1.0, TAUz = 1.0 and Esky = 0.0</li> <li>DOS2: TAUv = 1.0, Esky = 0.0, and TAUz = sin(e) for all bands with maximum wave length less than 1. (i.e. bands 4-6 MSS, 1-4 TM, and 1-4 ETM+) other bands TAUz = 1.0</li> <li>DOS3: TAUv = exp[-t/cos(sat_zenith)], TAUz = exp[-t/sin(e)], Esky = rayleigh</li> <li>DOS4: TAUv = exp[-t/cos(sat_zenith)], TAUz = exp[-t/sin(e)], Esky = PI * radiance_dark</li>
</ul><p><b>Attention</b>: Output radiance remain untouched (i.e. no set to 0.0 when it is negative) then they are possible negative values. However, output reflectance is set to 0.0 when is obtained a negative value.</p><h2>NOTES</h2>
<p>The output raster cell values can be rescaled with the <b>scale</b> parameter (e.g., with 100 in case of using reflectance output in <i>i.gensigset</i>).</p> <h3>On Landsat-8 metadata file</h3>
<p>NASA reports a structure of the L1G Metadata file (LDCM-DFCB-004.pdf) for Landsat Data Continuity Mission (i.e. Landsat-8).</p>
<p>NASA retains in MIN_MAX_RADIANCE group the necessary information to transform Digital Numbers (DN) in radiance values. Then, <i>i.landsat.toar</i> replaces the possible standard values with the metadata values. The results match with the values reported by the metada file in RADIOMETRIC_RESCALING group.</p>
<p>Also, NASA reports the same values of reflectance for all bands in max-min values and in gain-bias values. This is strange that all bands have the same range of reflectance. Also, they wrote in the web page as to calculate reflectance directly from DN, first with RADIOMETRIC_RESCALING values and second divided by sin(sun_elevation).</p>
<p>This is a simple rescaling</p> <ul> <li>reflectance = radiance / sun_radiance = (DN * RADIANCE_MULT + RADIANCE_ADD) / sun_radiance</li> <li>now reflectance = DN * REFLECTANCE_MULT + REFLECTANCE_ADD</li> <li>then REFLECTANCE_MULT = RADIANCE_MULT / sun_radiance</li> <li>and REFLECTANCE_ADD = RADIANCE_ADD / sun_radiance</li>
</ul> <p>The problem arises when we need ESUN values (not provided) to compute sun_radiance and DOS. We assume that REFLECTANCE_MAXIMUM corresponds to the RADIANCE_MAXIMUM, then</p> <ul> <li>REFLECTANCE_MAXIMUM / sin(e) = RADIANCE_MAXIMUM / sun_radiance</li> <li>Esun = (PI * d^2) * RADIANCE_MAXIMUM / REFLECTANCE_MAXIMUM</li>
</ul><p>where <i>d</i> is the earth-sun distance provided by metadata file or computed inside the program.</p><p>The <i>i.landsat.toar</i> reverts back the NASA rescaling to continue using Lmax, Lmin, and Esun values to compute the constant to convert DN to radiance and radiance to reflectance with the &quot;traditional&quot; equations and simple atmospheric corrections. <b>Attention</b>: When MAXIMUM values are not provided, <i>i.landsat.toar</i> tries to calculate Lmax, Lmin, and Esun from RADIOMETRIC_RESCALING (in tests the results were the same).</p> <h3>Calibration constants</h3>
<p>In verbose mode (flag <b>--verbose</b>), the program write basic satellite data and the parameters used in the transformations.</p>
<p>Production date is not an exact value but it is necessary to apply correct calibration constants, which were changed in the dates:</p> <ul> <li>Landsat-1 MSS: never</li> <li>Landsat-2 MSS: July 16, 1975</li> <li>Landsat-3 MSS: June 1, 1978</li> <li>Landsat-4 MSS: August 26, 1982 and April 1, 1983</li> <li>Landsat-4 TM: August 1, 1983 and January 15, 1984</li> <li>Landsat-5 MSS: April 6, 1984 and November 9, 1984</li> <li>Landsat-5 TM: May 4, 2003 and April, 2 2007</li> <li>Landsat-7 ETM+: July 1, 2000</li> <li>Landsat-8 OLI/TIRS: launched in 2013</li>
</ul> <h2>EXAMPLES</h2> <h3>Metadata file examples</h3>
<p>Transform digital numbers of Landsat-7 ETM+ in band rasters 203_30.1, 203_30.2 [...] to uncorrected at-sensor reflectance in output files 203_30.1_toar, 203_30.2_toar [...] and at-sensor temperature in output files 293_39.61_toar and 293_39.62_toar: <br/>
</p>
<pre>i.landsat.toar input=203_30. output=_toar \
  metfile=p203r030_7x20010620.met
</pre>
<p>or <br/>
</p>
<pre>i.landsat.toar input=L5121060_06020060714. \
  output=L5121060_06020060714_toar \
  metfile=L5121060_06020060714_MTL.txt
</pre>
<p>or <br/>
</p>
<pre>i.landsat.toar input=LC80160352013134LGN03_B output=toar \
  metfile=LC80160352013134LGN03_MTL.txt sensor=oli8 date=2013-05-14
</pre> <h3>DOS1 example</h3>
<p>DN to reflectance using DOS1: <br/>
</p>
<pre># rename channels or make a copy to match i.landsat.toar’s input scheme:
g.copy raster=lsat7_2002_10,lsat7_2002.1
g.copy raster=lsat7_2002_20,lsat7_2002.2
g.copy raster=lsat7_2002_30,lsat7_2002.3
g.copy raster=lsat7_2002_40,lsat7_2002.4
g.copy raster=lsat7_2002_50,lsat7_2002.5
g.copy raster=lsat7_2002_61,lsat7_2002.61
g.copy raster=lsat7_2002_62,lsat7_2002.62
g.copy raster=lsat7_2002_70,lsat7_2002.7
g.copy raster=lsat7_2002_80,lsat7_2002.8
</pre>
<p>Calculation of reflectance values from DN using DOS1 (metadata obtained from p016r035_7x20020524.met.gz): <br/>
</p>
<pre>i.landsat.toar input=lsat7_2002. output=lsat7_2002_toar. sensor=tm7 \
  method=dos1 date=2002-05-24 sun_elevation=64.7730999 \
  product_date=2004-02-12 gain=HHHLHLHHL
</pre>
<p>The resulting Landsat channels are named lsat7_2002_toar.1 .. lsat7_2002_toar.8.</p> <h2>REFERENCES</h2> <ul> <li>Chander G., B.L. Markham and D.L. Helder, 2009: Remote Sensing of Environment, vol. 113</li> <li>Chander G.H. and B. Markham, 2003: IEEE Transactions On Geoscience And Remote Sensing, vol. 41, no. 11.</li> <li>Chavez P.S., jr. 1996: Image-based atmospheric corrections - Revisited and Improved. Photogrammetric Engineering and Remote Sensing 62(9): 1025-1036.</li> <li>Huang et al: At-Satellite Reflectance, 2002: A First Order Normalization Of Landsat 7 ETM+ Images.</li> <li>R. Irish: Landsat 7. Science Data Users Handbook. February 17, 2007; 15 May 2011.</li> <li>Markham B.L. and J.L. Barker, 1986: Landsat MSS and TM Post-Calibration Dynamic Ranges, Exoatmospheric Reflectances and At-Satellite Temperatures. EOSAT Landsat Technical Notes, No. 1.</li> <li>Moran M.S., R.D. Jackson, P.N. Slater and P.M. Teillet, 1992: Remote Sensing of Environment, vol. 41.</li> <li>Song et al, 2001: Classification and Change Detection Using Landsat TM Data, When and How to Correct Atmospheric Effects? Remote Sensing of Environment, vol. 75.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.atcorr,</i> <i>i.colors.enhance,</i> <i>r.mapcalc,</i> <i>r.in.gdal</i> <i></i></p>
<p>Landsat Data Dictionary by USGS</p> <h2>AUTHOR</h2>
<p>E. Jorge Tizado (ej.tizado unileon es), Dept. Biodiversity and Environmental Management, University of León, Spain</p> <h2>SOURCE CODE</h2>
<p>Available at: i.landsat.toar source code (history)</p>
<p>Latest change: Tuesday Dec 23 23:30:51 2025 in commit: 2550be39b3524cf105ce856cb27ac8efaeef1bfb</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

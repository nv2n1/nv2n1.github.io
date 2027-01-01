---
title: "i.tasscap(1)"
name: "i-tasscap"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-tasscap/"
description: "i.tasscap – Performs Tasseled Cap (Kauth Thomas) transformation."
---

<p><i></i><b>i.tasscap</b> - Performs Tasseled Cap (Kauth Thomas) transformation.</p> <h2>KEYWORDS</h2>
<p>imagery, transformation, Landsat, MODIS, Worldview, Sentinel, Tasseled Cap transformation</p> <h2>SYNOPSIS</h2>
<p>i.tasscap i.tasscap --help i.tasscap input=name[,name,...] output=basename sensor=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>For Landsat4-7: bands 1, 2, 3, 4, 5, 7; for Landsat8: bands 2, 3, 4, 5, 6, 7; for MODIS: bands 1, 2, 3, 4, 5, 6, 7; for Sentinel-2: bands 1 to 12, 8A; for Worldview-2: bands 1, 2, 3, 4, 5, 6, 7, 8</dd> 
<dt><b>output</b>=<i>basename</i> <b>[required]</b></dt> 
<dd>basename for output raster map(s) <br/> Name for output basename raster map(s)</dd> 
<dt><b>sensor</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Satellite sensor <br/> Options: <i>landsat4_tm, landsat5_tm, landsat7_etm, landsat8_oli, modis, sentinel2, worldview2</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.tasscap</i> calculates Tasseled Cap (Kauth Thomas, TC) transformation for Landsat TM data (TM4, TM5, ETM7), MODIS and Sentinel-2 data. The tasseled cap transformation is effectively a compression method to reduce multiple spectral data into a few bands. The method was originally developed for understanding important phenomena of crop development in spectral space (Kauth and Thomas, 1976).</p>
<p>Tasseled cap coefficients for Landsat 7 ETM+ are at-satellite reflectance values (C. Huang et al., 2001), the conversion can be achieved with <i>i.landsat.toar</i>.</p>
<p>The following tasseled cap components are generated:</p> <ul> <li>tasscap.1: corresponds to brightness,</li> <li>tasscap.2: corresponds to greenness,</li> <li>tasscap.3: corresponds to wetness,</li> <li>tasscap.4: corresponds to atmospheric haze (only selected sensors: Landsat 5,7,8).</li>
</ul> <h2>EXAMPLE</h2>
<p>Calculation of TC maps from North Carolina Landsat 7 ETM scene: <br/>
</p>
<pre># See manual page of i.landsat.toar for pre-processing
g.region raster=lsat7_2002_toar.1 -p
i.tasscap sensor=landsat7_etm \
  input=lsat7_2002_toar.1,lsat7_2002_toar.2,lsat7_2002_toar.3,lsat7_2002_toar.4,lsat7_2002_toar.5,lsat7_2002_toar.7 \
  output=lsat7_2002_tasscap
</pre>
<p>Results:</p>

<table> <tr> <td>  <i>’Brightness’ Tasseled Cap component 1</i></td> <td> </td> <td>  <i>’Greenness’ Tasseled Cap component 2</i></td> </tr> <tr> <td>  <i>’Wetness’ Tasseled Cap component 3</i></td> <td> </td> <td>  <i>’Atmospheric haze’ Tasseled Cap component 4</i></td> </tr>
</table><h2>REFERENCES</h2> <ul> <li>LANDSAT-4/LANDSAT-5: TC-factor changed to CRIST et al. 1986, Proc. IGARSS 1986, p.1467</li> <li>Crist, E. P., 1985, A TM tasseled cap equivalent transformation for reflectance factor data, Remote Sensing of Environment, 17: 301-306.</li> <li>LANDSAT-7: TASSCAP factors cited from: DERIVATION OF A TASSELED CAP TRANSFORMATION BASED ON LANDSAT 7 AT-SATELLITE REFLECTANCE. Chengquan Huang, Bruce Wylie, Limin Yang, Collin Homer and Gregory Zylstra Raytheon ITSS, USGS EROS Data Center Sioux Falls, SD 57198, USA (PDF). This is published as well in INT. J. OF RS, 2002, VOL 23, NO. 8, 1741-1748.</li> <li>MODIS Tasseled Cap coefficients - Ref: Lobser &amp; Cohen (2007). MODIS tasseled cap: land cover characteristics expressed through transformed MODIS data. International Journal of Remote Sensing, Volume 28(22), Table 3</li> <li>Sentinel-2 Tasseled Cap coefficients - Ref: Nedkov, R. (2017). Orthogonal transformation of segmented images from the satellite Sentinel-2. Comptes rendus de l’Académie bulgare des sciences, 70:687-692.</li> <li>Yarbrough, L., Navulur, R., 2014, Presentation of the Kauth-Thomas transform for WorldView-2 reflectance data. Remote Sensing Letters. 5. DOI: 10.1080/2150704X.2014.885148.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.albedo,</i> <i>i.atcorr,</i> <i>i.landsat.toar,</i> <i>i.vi</i> <i></i></p> <h2>AUTHORS</h2>
<p>Dr. Agustin Lobo, original script, 1997</p>
<p>Markus Neteler, ITC-irst, 2001</p>
<p>Converted to Python by Glynn Clements</p>
<p>Code improvements by Leonardo Perathoner</p>
<p>Sentinel-2 support by Veronica Andreo</p>
<p>Worldview-2 support by Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: i.tasscap source code (history)</p>
<p>Latest change: Friday Jul 18 04:20:25 2025 in commit: 9c6890b933da3aad24b438f24dab0599d49edc2a</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

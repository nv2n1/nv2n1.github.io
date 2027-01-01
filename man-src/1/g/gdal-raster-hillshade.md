---
title: "gdal-raster-hillshade(1)"
name: "gdal-raster-hillshade"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-hillshade/"
description: "gdal-raster-hillshade – Generate a shaded relief map"
---

<p>gdal-raster-hillshade – Generate a shaded relief map</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster hillshade [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Generate a shaded relief map
Positional arguments:
  -i, --input &lt;INPUT&gt;                                  Input raster datasets [required] [not available in pipelines]
  -o, --output &lt;OUTPUT&gt;                                Output raster dataset [required] [not available in pipelines]
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
  -q, --quiet                                          Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format ("GDALG" allowed) [not available in pipelines]
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
                                                       Mutually exclusive with --append
  --append                                             Append as a subdataset to existing output [not available in pipelines]
                                                       Mutually exclusive with --overwrite
  -b, --band &lt;BAND&gt;                                    Input band (1-based index) (default: 1)
  -z, --zfactor &lt;ZFACTOR&gt;                              Vertical exaggeration used to pre-multiply the elevations
  --xscale &lt;XSCALE&gt;                                    Ratio of vertical units to horizontal X axis units
  --yscale &lt;YSCALE&gt;                                    Ratio of vertical units to horizontal Y axis units
  --azimuth &lt;AZIMUTH&gt;                                  Azimuth of the light, in degrees (default: 315)
  --altitude &lt;ALTITUDE&gt;                                Altitude of the light, in degrees (default: 45)
  --gradient-alg &lt;GRADIENT-ALG&gt;                        Algorithm used to compute terrain gradient. GRADIENT-ALG=Horn|ZevenbergenThorne (default: Horn)
  --variant &lt;VARIANT&gt;                                  Variant of the hillshading algorithm. VARIANT=regular|combined|multidirectional|Igor (default: regular)
  --no-edges                                           Do not try to interpolate values at dataset edges or close to nodata values
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster hillshade</b> generates a shaded relief map, from any GDAL-supported elevation raster.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p>
<p>It generates an 8-bit raster with a nice shaded relief effect. It is very useful for visualizing the terrain. You can optionally specify the azimuth and altitude of the light source, a vertical exaggeration factor and scaling factors to account for differences between vertical and horizontal units.</p>
<p>The value 0 is used as the output nodata value. A nodata value in the target dataset will be emitted if at least one pixel set to the nodata value is found in the 3x3 window centered around each source pixel. By default, the algorithm will compute values at image edges or if a nodata value is found in the 3x3 window, by interpolating missing values, unless <i>--no-edges</i> is specified, in which case a 1-pixel border around the image will be set with the nodata value.</p>
<p>In general, it assumes that x, y and z units are identical. However, if none of <i>--xscale</i> and <i>--yscale</i> are specified, and the CRS is a geographic or projected CRS, it will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed using <i>gdal raster reproject</i>.</p>
<p>If x (east-west) and y (north-south) units are identical, but z (elevation) units are different, the <i>--xscale</i> and <i>--yscale</i> can be used to set the ratio of vertical units to horizontal. For geographic CRS near the equator, where units of latitude and units of longitude are similar, elevation (z) units can be converted to be compatible by using scale=370400 (if elevation is in feet) or scale=111120 (if elevation is in meters). For locations not near the equator, the <i>--xscale</i> value can be taken as the <i>--yscale</i> value multiplied by the cosine of the mean latitude of the raster.</p> <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--altitude &lt;ALTITUDE&gt;</b></dt> 
<dd>Altitude of the light, in degrees. 90 if the light comes from above the DEM, 0 if it is raking light. The default value is 45 degree. <p>This option is mutually exclusive with <b>--variant=Igor</b>.</p> </dd>
</dl><dl> 
<dt><b>--azimuth &lt;AZIMUTH&gt;</b></dt> 
<dd>Azimuth of the light, in degrees. 0 if it comes from the top of the raster, 90 from the east, ... The default value, 315, should rarely be changed as it is the value generally used to generate shaded maps. <p>This option is mutually exclusive with <b>--variant=multidirectional</b>.</p> </dd>
</dl><dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Index (starting at 1) of the band to which the hillshade must be computed.</dd>
</dl><dl> 
<dt><b>--gradient-alg Horn|ZevenbergenThorne</b></dt> 
<dd>Algorithm used to compute terrain gradient. The default is <b>Horn</b>. The literature suggests Zevenbergen &amp; Thorne to be more suited to smooth landscapes, whereas Horn's formula to perform better on rougher terrain.</dd>
</dl><dl> 
<dt><b>--no-edges</b></dt> 
<dd>Do not try to interpolate values at dataset edges or close to nodata values</dd>
</dl><dl> 
<dt><b>--variant regular|combined|multidirectional|Igor</b></dt> 
<dd>Variant of the hillshading algorithm:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>regular</b>: the hillshade values combines the computed slope with the azimuth and altitude of the illumination according to:</dd>
</dl> <p> <br/> {Hillshade} = 1 + 254.0 * ((\sin(altitude) * cos(slope)) + (cos(altitude) * sin(slope) * cos(azimuth - \frac{\pi}{2} - aspect)))</p>

<ul> <li><b>combined</b>: combined shading, a combination of slope and oblique shading.</li> <li><b>multidirectional</b>: multidirectional shading, a combination of hillshading illuminated from 225 deg, 270 deg, 315 deg, and 360 deg azimuth. Applies the formula of <i>http://pubs.usgs.gov/of/1992/of92-422/of92-422.pdf</i></li> <li><b>Igor</b>: shading which tries to minimize effects on other map features beneath. Igor's hillshading uses formula from Maperitive: <i>http://maperitive.net/docs/Commands/GenerateReliefImageIgor.html</i></li>
</ul>
<dl> 
<dt><b>--xscale &lt;scale&gt;</b></dt> 
<dd>Added in version 3.11.  <p>Ratio of vertical units to horizontal X axis units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet).</p> <p>If none of <i>--xscale</i> and <i>--yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdal raster hillshade</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>If <i>--xscale</i> is specified, <i>--yscale</i> must also be specified.</p> </dd>
</dl><dl> 
<dt><b>--yscale &lt;scale&gt;</b></dt> 
<dd>Added in version 3.11.  <p>Ratio of vertical units to horizontal Y axis units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet)</p> <p>If none of <i>--xscale</i> and <i>--yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdal raster hillshade</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>If <i>--yscale</i> is specified, <i>--xscale</i> must also be specified.</p> </dd>
</dl><dl> 
<dt><b>-z, --zfactor &lt;ZFACTOR&gt;</b></dt> 
<dd>Vertical exaggeration used to pre-multiply the elevations</dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--append</b></dt> 
<dd>Append input raster as a new subdataset to an existing output file. Only works with drivers that support adding subdatasets such as <i>GTiff -- GeoTIFF File Format</i> and <i>GPKG -- GeoPackage raster</i> This also creates the output dataset if it does not exist yet.</dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;</b></dt> 
<dd>Which output raster format to use. Allowed values may be given by <b>gdal --formats | grep raster | grep rw | sort</b></dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Generates a shaded relief map from a DTED0 file, using a vertical exaggeration factor of 30.</h3> 
<pre>$ gdal raster hillshade --zfactor=30 n43.dt0 out.tif --overwrite
</pre>
<h3>Example 2: Combine the output of shaded relief map and hypsometric rendering on a DEM to create a colorized shaded relief map.</h3> 
<pre>$ gdal pipeline read n43.tif ! \
                color-map --color-map color_file.txt ! \
                blend --operator=hsv-value --overlay \
                    [ read n43.tif ! hillshade -z 30 ] ! \
                write out.tif --overwrite
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

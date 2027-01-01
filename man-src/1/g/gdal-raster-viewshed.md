---
title: "gdal-raster-viewshed(1)"
name: "gdal-raster-viewshed"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-viewshed/"
description: "gdal-raster-viewshed – Compute the viewshed of a raster dataset."
---

<p>gdal-raster-viewshed – Compute the viewshed of a raster dataset.</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster viewshed [OPTIONS] &lt;INPUT&gt; &lt;OUTPUT&gt;
Compute the viewshed of a raster dataset.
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
  -p, --pos, --position &lt;X,Y&gt; or &lt;X,Y,H&gt;               Observer position [2..3 values]
  -z, --height &lt;HEIGHT&gt;                                Observer height
  --sd-filename &lt;SD-FILENAME&gt;                          Filename of standard-deviation raster
  --target-height &lt;TARGET-HEIGHT&gt;                      Height of the target above the DEM surface in the height unit of the DEM. (default: 0)
  --mode &lt;MODE&gt;                                        Sets what information the output contains.. MODE=normal|DEM|ground|cumulative (default: normal)
  --max-distance &lt;MAX-DISTANCE&gt;                        Maximum distance from observer to compute visibility. It is also used to clamp the extent of the output raster.
  --min-distance &lt;MIN-DISTANCE&gt;                        Mask all cells less than this distance from the observer. Must be less than 'max-distance'.
  --start-angle &lt;START-ANGLE&gt;                          Mask all cells outside of the arc ('start-angle', 'end-angle'). Clockwise degrees from north. Also used to clamp the extent of the output raster.
  --end-angle &lt;END-ANGLE&gt;                              Mask all cells outside of the arc ('start-angle', 'end-angle'). Clockwise degrees from north. Also used to clamp the extent of the output raster.
  --high-pitch &lt;HIGH-PITCH&gt;                            Mark all cells out-of-range where the observable height would be higher than the 'high-pitch' angle from the observer. Degrees from horizontal - positive is up. Must be greater than 'low-pitch'.
  --low-pitch &lt;LOW-PITCH&gt;                              Bound observable height to be no lower than the 'low-pitch' angle from the observer. Degrees from horizontal - positive is up. Must be less than 'high-pitch'.
  --curvature-coefficient &lt;CURVATURE-COEFFICIENT&gt;      Coefficient to consider the effect of the curvature and refraction.
  -b, --band &lt;BAND&gt;                                    Input band (1-based index) (default: 1)
  --visible-value &lt;VISIBLE-VALUE&gt;                      Pixel value to set for visible areas (default: 255)
  --invisible-value &lt;INVISIBLE-VALUE&gt;                  Pixel value to set for invisible areas (default: 0)
  --maybe-visible-value &lt;MAYBE-VISIBLE-VALUE&gt;          Pixel value to set for potentially visible areas (default: 2)
  --out-of-range-value &lt;OUT-OF-RANGE-VALUE&gt;            Pixel value to set for the cells that fall outside of the range specified by the observer location and the maximum distance (default: 0)
  --output-nodata &lt;OUTPUT-NODATA&gt;                      The value to be set for the cells in the output raster that have no data.
  --observer-spacing &lt;OBSERVER-SPACING&gt;                Cell Spacing between observers (default: 10)
  -j, --num-threads &lt;NUM-THREADS&gt;                      Number of jobs (or ALL_CPUS) (default: 3)
Advanced Options:
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster viewshed</b> creates a binary visibility raster from one band of the input raster elevation model (DEM). The output raster will be of type Byte. Using the <b>DEM</b> or <b>ground</b> values of <i>--mode</i> can also create a minimum visible height raster of type Float64.</p>
<p>It uses the method defined in <i>[Wang2000]</i> for a user defined point.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i> (since GDAL 3.12)</p>
<p>Added in version 3.12.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a raster dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a temporary dataset will be generated, which may cause significant processing time at opening.</p><h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-b, --band &lt;band&gt;</b></dt> 
<dd>Select an input band containing the DEM data. Bands are numbered from 1. Only a single band can be used. Only the part of the raster within the specified maximum distance around the observer point is processed.</dd>
</dl><dl> 
<dt><b>--curvature-coefficient &lt;value&gt;</b></dt> 
<dd>Coefficient to consider the effect of the curvature and refraction. When calculating visibility between two points (i.e. Line Of Sight or Viewshed), The magnitude of this effect varies with atmospheric conditions and depends on the wavelength. <p>Different applications for calculating visibility use different interchangeable notation to describe this phenomena: Refraction Coefficient, Curvature Coefficient, and Sphere Diameter Factor. gdal_viewshed uses the Curvature Coefficient notation.</p> <p> <br/> {CurvCoeff}=1-{RefractionCoeff} <br/></p> <p>Changes in air density curve the light downward causing an observer to see further and the earth to appear less curved, as if the sphere (earth) diameter is larger then it actually is. The ratio between that imaginary sphere diameter and the actual sphere diameter is given by the formula:</p> <p> <br/> {SphereDiameterFactor}=1/{CurvCoeff}=1/(1-{RefractionCoeff})</p>   <p>For visible light, the standard atmospheric refraction coefficient that is generally used is 1/7. Thus the default value (since GDAL 3.4) for CurvCoeff that gdal_viewshed uses is 0.85714 (=~ 1-1/7) for Earth CRS. Starting with GDAL 3.6, for non-Earth CRS (those whole semi-major axis differs by more than 5% with the one of WGS 84), CurvCoeff default value is 1.0, to account for the no refraction use case.</p> <p>The height of the DEM is corrected according to the following formula:</p> <p> <br/> Height_{Corrected}=Height_{DEM}-{CurvCoeff}\frac{{TargetDistance}^2}{SphereDiameter} <br/></p> <p>Typical coefficient values are given in the table below (use Curvature Coeff value for the cc option)</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Use Case</td> <td style="border-right-style: solid;">Refraction Coeff</td> <td style="border-right-style: solid;"><b>Curvature Coeff</b></td> <td>Sphere Diameter Factor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">No Refraction</td> <td style="border-right-style: solid;">0</td> <td style="border-right-style: solid;">1</td> <td>1</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Visible Light</td> <td style="border-right-style: solid;">1/7</td> <td style="border-right-style: solid;">6/7 (=~0.85714)</td> <td>7/6 (=~1.1666)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Radio Waves</td> <td style="border-right-style: solid;">0.25 ~ 0.325</td> <td style="border-right-style: solid;">0.75 ~ 0.675</td> <td>1.33 ~ 1.48</td> </tr> <tr> <td style="border-right-style: solid;">Flat Earth</td> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">0</td> <td>inf</td> </tr> </table> </dd>
</dl><dl> 
<dt><b>--end-angle &lt;value&gt;</b></dt> 
<dd>Added in version 3.12.  <p>End angle for visibility. Measured clockwise from 0 North, in degree. (Not supported in cumulative mode)</p> </dd>
</dl><dl> 
<dt><b>-z, --height &lt;HEIGHT&gt;</b></dt> 
<dd>Observer height</dd>
</dl><dl> 
<dt><b>--high-pitch &lt;value&gt;</b></dt> 
<dd>Added in version 3.12.  <p>High angle for visibility. Measured up from 0 horizontal, in degree. Input values above the high pitch are marked out of range. Must be greater than '--low-pitch'. (Not supported in cumulative mode)</p> </dd>
</dl><dl> 
<dt><b>--invisible-value &lt;value&gt;</b></dt> 
<dd>Pixel value to set for invisible areas. (Not supported in cumulative mode) Default: 0</dd>
</dl><dl> 
<dt><b>--low-pitch &lt;value&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Low angle for visibility. Measured up from 0 horizontal, in degree. Input cell values below the pitch are are clamped to be no lower than the intersection of the angle. Must be less than '--high-pitch'. (Not supported in cumulative mode)</p> </dd>
</dl><dl> 
<dt><b>--max-distance &lt;value&gt;</b></dt> 
<dd>Maximum distance from observer to compute visibility. It is also used to clamp the extent of the output raster. (Not supported in cumulative mode)</dd>
</dl><dl> 
<dt><b>--min-distance &lt;value&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Minimum distance from observer to compute visibility. Must be less than '--max-distance' (Not supported in cumulative mode)</p> </dd>
</dl><dl> 
<dt><b>--mode normal|DEM|ground|cumulative</b></dt> 
<dd>Sets what information the output contains.</dd>
</dl> <ul> <li><b>normal</b> (the default) returns a raster of type Byte containing visible locations.</li> <li><b>DEM</b> and <b>ground</b> return a raster of type Float64 containing the minimum target height for the target to be visible from the DEM surface or ground level respectively. That is to say, if the minimum target height for the target to be visible at a point is <b>h</b> and the value of the input raster at that point is <b>E</b>, for <b>DEM</b>, <b>E + h</b> will be the output value. For <b>ground</b>, <b>h</b> will be output value. Options <b>--target-height</b>, <b>--invisible-value</b> and <b>--visible-value</b> will be ignored.</li> <li><b>cumulative</b> creates an eight bit raster the same size as the input raster where each cell represents the relative observability from a grid of observer points. See the <i>--observer-spacing</i> option.</li>
</ul>
<dl> 
<dt><b>-j, --num-threads &lt;value&gt;</b></dt> 
<dd>Number of jobs to run at once. (only supported in cumulative mode). Default: 3</dd>
</dl><dl> 
<dt><b>--observer-spacing &lt;value&gt;</b></dt> 
<dd>Cell spacing between observers (only supported in cumulative mode). Default: 10</dd>
</dl><dl> 
<dt><b>--out-of-range-value &lt;value&gt;</b></dt> 
<dd>Pixel value to set for the cells that fall outside of the range specified by the observer location and the maximum distance. (Not supported in cumulative mode) Default: 0</dd>
</dl><dl> 
<dt><b>--output-nodata &lt;value&gt;</b></dt> 
<dd>The value to be set for the cells in the output raster that have no data. <p><b>NOTE:</b></p> </dd>
</dl> <p>Currently, no special processing of input cells at a nodata value is done (which may result in erroneous results).</p><dl> 
<dt><b>-p, --pos, --position &lt;X,Y&gt; or &lt;X,Y,H&gt;</b></dt> 
<dd>The X,Y or X,Y,H(Height) position of the observer (in SRS units for X and Y, and in the height unit of the DEM for H). If the coordinate is outside of the raster, all space between the observer and the raster is assumed not to occlude visibility of the raster. (Not supported in cumulative mode.) If H is not specified, it defaults to 2.</dd>
</dl><dl> 
<dt><b>--start-angle &lt;value&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Start angle for visibility. Measured clockwise from 0 North, in degree. (Not supported in cumulative mode)</p> </dd>
</dl><dl> 
<dt><b>--target-height &lt;value&gt;</b></dt> 
<dd>The height of the target above the DEM surface in the height unit of the DEM. Default: 0</dd>
</dl><dl> 
<dt><b>--visible-value &lt;value&gt;</b></dt> 

</dl> <p>Pixel value to set for visible areas. (Not supported in cumulative mode) Default: 255</p><p>Added in version 3.13.</p>
<dl> 
<dt><b>--sd-filename &lt;value&gt;</b></dt> 
<dd>Filename of raster containing standard deviations of the input raster values. The raster always comes from band 1 and the size must match that of the input raster.</dd>
</dl><dl> 
<dt><b>--maybe-visible-value &lt;value&gt;</b></dt> 
<dd>Pixel value to set for visible areas. (Not supported in cumulative mode) Default: 255</dd>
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
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Screenshot of 2 combined viewshed analysis, with the yellow pixels showing the area that is visible from the both observation locations (the green dots), while the small green area is only visible from one location.</p> <p>[image]</p><p>Create a viewshed raster with a radius of 500 for a person standing at location (-10147017, 5108065).</p> 
<pre>gdal raster viewshed --max-distance=500 --pos=-10147017,5108065 source.tif destination.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

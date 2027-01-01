---
title: "gdal_viewshed(1)"
name: "gdal_viewshed"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_viewshed/"
description: "gdal_viewshed – Calculates a viewshed raster from an input raster DEM for a user defined point"
---

<p>gdal_viewshed – Calculates a viewshed raster from an input raster DEM for a user defined point</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal_viewshed [--help] [--long-usage] [--help-general]
                     [-of &lt;output_format&gt;] [-ox &lt;value&gt;] [-oy &lt;value&gt;]
                     [-oz &lt;value&gt;] [-vv &lt;value&gt;] [-iv &lt;value&gt;] [-ov &lt;value&gt;]
                     [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-a_nodata &lt;value&gt;] [-tz &lt;value&gt;]
                     [-md &lt;value&gt;] [-j &lt;value&gt;] [-cc &lt;value&gt;] [-b &lt;value&gt;]
                     [-om NORMAL|DEM|GROUND|ACCUM] [-os &lt;value&gt;] [-sd &lt;value&gt;]
                     [--quiet]
                     &lt;src_filename&gt; &lt;dst_filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>By default the <b>gdal_viewshed</b> generates a binary visibility raster from one band of the input raster elevation model (DEM). The output raster will be of type Byte. With the -mode flag can also return a minimum visible height raster of type Float64.</p>
<p><b>NOTE:</b></p> <p>The algorithm as implemented currently will only output meaningful results if the georeferencing is in a projected coordinate reference system.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster viewshed</i></p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Select an input band <b>band</b> containing the DEM data. Bands are numbered from 1. Only a single band can be used. Only the part of the raster within the specified maximum distance around the observer point is processed.</dd>
</dl><dl> 
<dt><b>-a_nodata &lt;value&gt;</b></dt> 
<dd>The value to be set for the cells in the output raster that have no data. <p><b>NOTE:</b></p> </dd>
</dl> <p>Currently, no special processing of input cells at a nodata value is done (which may result in erroneous results).</p><dl> 
<dt><b>-ox &lt;value&gt;</b></dt> 
<dd>The X position of the observer (in SRS units). If the coordinate is outside of the raster, all space between the observer and the raster is assumed not to occlude visibility of the raster. (Not supported in cumulative mode.)</dd>
</dl><dl> 
<dt><b>-oy &lt;value&gt;</b></dt> 
<dd>The Y position of the observer (in SRS units). If the coordinate is outside of the raster, all space between the observer and the raster is assumed not to occlude visibility of the raster. (Not supported in cumulative mode.)</dd>
</dl><dl> 
<dt><b>-oz &lt;value&gt;</b></dt> 
<dd>The height of the observer above the DEM surface in the height unit of the DEM. Default: 2</dd>
</dl><dl> 
<dt><b>-tz &lt;value&gt;</b></dt> 
<dd>The height of the target above the DEM surface in the height unit of the DEM. Default: 0</dd>
</dl><dl> 
<dt><b>-md &lt;value&gt;</b></dt> 
<dd>Maximum distance from observer to compute visibility. It is also used to clamp the extent of the output raster. (Not supported in cumulative mode)</dd>
</dl><dl> 
<dt><b>-cc &lt;value&gt;</b></dt> 
<dd>Coefficient to consider the effect of the curvature and refraction. When calculating visibility between two points (i.e. Line Of Sight or Viewshed), The magnitude of this effect varies with atmospheric conditions and depends on the wavelength. <p>Different applications for calculating visibility use different interchangeable notation to describe this phenomena: Refraction Coefficient, Curvature Coefficient, and Sphere Diameter Factor. gdal_viewshed uses the Curvature Coefficient notation.</p> <p> <br/> {CurvCoeff}=1-{RefractionCoeff} <br/></p> <p>Changes in air density curve the light downward causing an observer to see further and the earth to appear less curved, as if the sphere (earth) diameter is larger then it actually is. The ratio between that imaginary sphere diameter and the actual sphere diameter is given by the formula:</p> <p> <br/> {SphereDiameterFactor}=1/{CurvCoeff}=1/(1-{RefractionCoeff})</p>   <p>For visible light, the standard atmospheric refraction coefficient that is generally used is 1/7. Thus the default value (since GDAL 3.4) for CurvCoeff that gdal_viewshed uses is 0.85714 (=~ 1-1/7) for Earth CRS. Starting with GDAL 3.6, for non-Earth CRS (those whole semi-major axis differs by more than 5% with the one of WGS 84), CurvCoeff default value is 1.0, to account for the no refraction use case.</p> <p>The height of the DEM is corrected according to the following formula:</p> <p> <br/> Height_{Corrected}=Height_{DEM}-{CurvCoeff}\frac{{TargetDistance}^2}{SphereDiameter} <br/></p> <p>Typical coefficient values are given in the table below (use Curvature Coeff value for the cc option)</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Use Case</td> <td style="border-right-style: solid;">Refraction Coeff</td> <td style="border-right-style: solid;"><b>Curvature Coeff</b></td> <td>Sphere Diameter Factor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">No Refraction</td> <td style="border-right-style: solid;">0</td> <td style="border-right-style: solid;">1</td> <td>1</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Visible Light</td> <td style="border-right-style: solid;">1/7</td> <td style="border-right-style: solid;">6/7 (=~0.85714)</td> <td>7/6 (=~1.1666)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Radio Waves</td> <td style="border-right-style: solid;">0.25 ~ 0.325</td> <td style="border-right-style: solid;">0.75 ~ 0.675</td> <td>1.33 ~ 1.48</td> </tr> <tr> <td style="border-right-style: solid;">Flat Earth</td> <td style="border-right-style: solid;">1</td> <td style="border-right-style: solid;">0</td> <td>inf</td> </tr> </table> </dd>
</dl><dl> 
<dt><b>-iv &lt;value&gt;</b></dt> 
<dd>Pixel value to set for invisible areas. (Not supported in cumulative mode) Default: 0</dd>
</dl><dl> 
<dt><b>-ov &lt;value&gt;</b></dt> 
<dd>Pixel value to set for the cells that fall outside of the range specified by the observer location and the maximum distance. (Not supported in cumulative mode) Default: 0</dd>
</dl><dl> 
<dt><b>-vv &lt;value&gt;</b></dt> 
<dd>Pixel value to set for visible areas. (Not supported in cumulative mode) Default: 255</dd>
</dl><dl> 
<dt><b>-om &lt;output mode&gt;</b></dt> 
<dd>Sets what information the output contains. <p>Possible values: NORMAL, DEM, GROUND, ACCUM</p> <p>NORMAL returns a raster of type Byte containing visible locations.</p> <p>DEM and GROUND will return a raster of type Float64 containing the minimum target height for target to be visible from the DEM surface or ground level respectively. That is to say, if the minimum target height for the target to be visible at a point is <b>h</b> and the value of the input raster at that point is <b>E</b>, for <b>DEM</b>, <b>E + h</b> will be the output value. For <b>ground</b>, <b>h</b> will be output value. Flags -tz, -iv and -vv will be ignored.</p> <p>Cumulative (ACCUM) mode will create an eight bit raster the same size as the input raster where each cell represents the relative observability from a grid of observer points. See the -os option.</p> <p>Default NORMAL</p> </dd>
</dl><dl> 
<dt><b>-os &lt;value&gt;</b></dt> 
<dd>Cell Spacing between observers (only supported in cumulative mode) Default: 10</dd>
</dl><dl> 
<dt><b>-j &lt;value&gt;</b></dt> 
<dd>Number of jobs to run at once. (only supported in cumulative mode) Default: 3</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>Functionality of this utility can be done from C with <i>GDALViewshedGenerate()</i>.</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Screenshot of 2 combined viewshed analysis, with the yellow pixels showing the area that is visible from the both observation locations (the green dots), while the small green area is only visible from one location.</p> <p>[image]</p><p>Create a viewshed raster with a radius of 500 for a person standing at location (-10147017, 5108065).</p> 
<pre>gdal_viewshed -md 500 -ox -10147017 -oy 5108065 source.tif destination.tif
</pre>
<h2>REFERENCE</h2>
<dl> 
<dt>[Wang2000]</dt> 
<dd>Generating Viewsheds without Using Sightlines. Wang, Jianjun, Robinson, Gary J., and White, Kevin. Photogrammetric Engineering and Remote Sensing. p81. <i>https://www.asprs.org/wp-content/uploads/pers/2000journal/january/2000_jan_87-90.pdf</i></dd>
</dl> <h2>AUTHOR</h2>
<p>Tamas Szekeres &lt;szekerest@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

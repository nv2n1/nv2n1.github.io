---

title: "gdaldem(1)"
name: "gdaldem"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdaldem/"
description: "gdaldem – Tools to analyze and visualize DEMs."
---

<p>gdaldem – Tools to analyze and visualize DEMs.</p> <h2>SYNOPSIS</h2>
<pre><code>gdaldem [--help] [--help-general] &lt;mode&gt; &lt;input&gt; &lt;output&gt; &lt;options&gt;</code></pre><p>From any GDAL-supported elevation raster:</p><p>Generate a shaded relief map:</p><pre><code>gdaldem hillshade &lt;input_dem&gt; &lt;output_hillshade&gt;
            [-z &lt;zfactor&gt;] [[-s &lt;scale&gt;] | [-xscale &lt;xscale&gt; -yscale &lt;yscale&gt;]]
            [-az &lt;azimuth&gt;] [-alt &lt;altitude&gt;]
            [-alg ZevenbergenThorne] [-combined | -multidirectional | -igor]
            [-compute_edges] [-b &lt;Band&gt;] [-of &lt;format&gt;] [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-q]</code></pre><p>Generate a slope map:</p><pre><code>gdaldem slope &lt;input_dem&gt; &lt;output_slope_map&gt;
            [-p] [[-s &lt;scale&gt;] | [-xscale &lt;xscale&gt; -yscale &lt;yscale&gt;]]
            [-alg ZevenbergenThorne]
            [-compute_edges] [-b &lt;band&gt;] [-of &lt;format&gt;] [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-q]</code></pre><p>Generate an aspect map, outputs a 32-bit float raster with pixel values from 0-360 indicating azimuth:</p><pre><code>gdaldem aspect &lt;input_dem&gt; &lt;output_aspect_map&gt;
            [-trigonometric] [-zero_for_flat]
            [-alg ZevenbergenThorne]
            [-compute_edges] [-b &lt;band&gt;] [-of format] [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-q]</code></pre><p>Generate a color relief map:</p><pre><code>gdaldem color-relief &lt;input_dem&gt; &lt;color_text_file&gt; &lt;output_color_relief_map&gt;
             [-alpha] [-exact_color_entry | -nearest_color_entry]
             [-b &lt;band&gt;] [-of format] [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-q]
where color_text_file contains lines of the format "elevation_value red green blue [alpha]". If alpha column is present it can be enabled for use with '-alpha'.</code></pre><p>Generate a Terrain Ruggedness Index (TRI) map:</p><pre><code>gdaldem TRI input_dem output_TRI_map
            [-alg Wilson|Riley]
            [-compute_edges] [-b Band (default=1)] [-of format] [-q]</code></pre><p>Generate a Topographic Position Index (TPI) map:</p><pre><code>gdaldem TPI &lt;input_dem&gt; &lt;output_TPI_map&gt;
            [-compute_edges] [-b &lt;band&gt;] [-of &lt;format&gt;] [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-q]</code></pre><p>Generate a roughness map:</p><pre><code>gdaldem roughness &lt;input_dem&gt; &lt;output_roughness_map&gt;
            [-compute_edges] [-b &lt;band&gt;] [-of &lt;format&gt;] [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-q]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdaldem</b> generates output rasters using different algorithms for terrain analysis.</p>
<p>In general, it assumes that x, y and z units are identical. However, for hillshade and slope computation, starting with GDAL 3.11, if none of <i>-scale</i>, <i>-xscale</i> and <i>-yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdaldem</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p>
<p>For hillshade and slope computation, if x (east-west) and y (north-south) units are identical, but z (elevation) units are different, the <i>-scale</i> option (or <i>-xscale</i> and <i>-yscale</i>) can be used to set the ratio of vertical units to horizontal. For LatLong projections near the equator, where units of latitude and units of longitude are similar, elevation (z) units can be converted to be compatible by using scale=370400 (if elevation is in feet) or scale=111120 (if elevation is in meters). For locations not near the equator, it would be best to reproject your grid using gdalwarp before using gdaldem.</p> <dl> 
<dt><b>&lt;mode&gt;</b></dt> 
<dd>Where &lt;mode&gt; is one of the seven available modes:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>hillshade</b></dd>
</dl> <p>Generate a shaded relief map from any GDAL-supported elevation raster.</p><dl> 
<dt>•</dt> 
<dd><b>slope</b></dd>
</dl> <p>Generate a slope map from any GDAL-supported elevation raster.</p><dl> 
<dt>•</dt> 
<dd><b>aspect</b></dd>
</dl> <p>Generate an aspect map from any GDAL-supported elevation raster.</p><dl> 
<dt>•</dt> 
<dd><b>color-relief</b></dd>
</dl> <p>Generate a color relief map from any GDAL-supported elevation raster.</p><dl> 
<dt>•</dt> 
<dd><b>TRI</b></dd>
</dl> <p>Generate a map of Terrain Ruggedness Index from any GDAL-supported elevation raster.</p><dl> 
<dt>•</dt> 
<dd><b>TPI</b></dd>
</dl> <p>Generate a map of Topographic Position Index from any GDAL-supported elevation raster.</p><dl> 
<dt>•</dt> 
<dd><b>roughness</b></dd>
</dl> <p>Generate a map of roughness from any GDAL-supported elevation raster.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p>
<ul> <li><i>gdal raster aspect</i></li> <li><i>gdal raster color-map</i></li> <li><i>gdal raster hillshade</i></li> <li><i>gdal raster slope</i></li> <li><i>gdal raster tpi</i></li> <li><i>gdal raster tri</i></li>
</ul>
<p>The following general options are available:</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>&lt;input_dem&gt;</b></dt> 
<dd>The input DEM raster to be processed</dd>
</dl><dl> 
<dt><b>&lt;output_xxx_map&gt;</b></dt> 
<dd>The output raster produced</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format.</dd>
</dl> <p>If not specified, the format is guessed from the extension (previously was <i>GTiff -- GeoTIFF File Format</i>). Use the short format name.</p><dl> 
<dt><b>-compute_edges</b></dt> 
<dd>Do the computation at raster edges and near nodata values</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Select an input band to be processed. Bands are numbered from 1.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><p>For all algorithms, except color-relief, a nodata value in the target dataset will be emitted if at least one pixel set to the nodata value is found in the 3x3 window centered around each source pixel. The consequence is that there will be a 1-pixel border around each image set with nodata value.</p> <p>If <i>-compute_edges</i> is specified, gdaldem will compute values at image edges or if a nodata value is found in the 3x3 window, by interpolating missing values.</p><h2>MODES</h2> <h3>hillshade</h3>
<p>This command outputs an 8-bit raster with a nice shaded relief effect. It’s very useful for visualizing the terrain. You can optionally specify the azimuth and altitude of the light source, a vertical exaggeration factor and a scaling factor to account for differences between vertical and horizontal units.</p>
<p>The value 0 is used as the output nodata value.</p>
<p>The following specific options are available :</p> <dl> 
<dt><b>-alg Horn|ZevenbergenThorne</b></dt> 
<dd>The literature suggests Zevenbergen &amp; Thorne to be more suited to smooth landscapes, whereas Horn's formula to perform better on rougher terrain.</dd>
</dl><dl> 
<dt><b>-z &lt;factor&gt;</b></dt> 
<dd>Vertical exaggeration used to pre-multiply the elevations</dd>
</dl><dl> 
<dt><b>-s &lt;scale&gt;</b></dt> 
<dd>Ratio of vertical units to horizontal units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet). <p>Starting with GDAL 3.11, if none of <i>-scale</i>, <i>-xscale</i> and <i>-yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdaldem</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>The effect of this option is the same as specifying <i>-xscale</i> and <i>-yscale</i> with the same value as <i>-scale</i>. <i>-scale</i> is mutually exclusive with <i>-xscale</i> and <i>-yscale</i></p> </dd>
</dl><dl> 
<dt><b>-xscale &lt;scale&gt;</b></dt> 
<dd>Added in version 3.11.  <p>Ratio of vertical units to horizontal X axis units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet).</p> <p>Starting with GDAL 3.11, if none of <i>-scale</i>, <i>-xscale</i> and <i>-yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdaldem</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>If <i>-xscale</i> is specified, <i>-yscale</i> must also be specified.</p> </dd>
</dl><dl> 
<dt><b>-yscale &lt;scale&gt;</b></dt> 
<dd>Added in version 3.11.  <p>Ratio of vertical units to horizontal Y axis units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet)</p> <p>Starting with GDAL 3.11, if none of <i>-scale</i>, <i>-xscale</i> and <i>-yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdaldem</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>If <i>-yscale</i> is specified, <i>-xscale</i> must also be specified.</p> </dd>
</dl><dl> 
<dt><b>-az &lt;azimuth&gt;</b></dt> 
<dd>Azimuth of the light, in degrees. 0 if it comes from the top of the raster, 90 from the east, ... The default value, 315, should rarely be changed as it is the value generally used to generate shaded maps.</dd>
</dl><dl> 
<dt><b>-alt &lt;altitude&gt;</b></dt> 
<dd>Altitude of the light, in degrees. 90 if the light comes from above the DEM, 0 if it is raking light.</dd>
</dl><dl> 
<dt><b>-combined</b></dt> 
<dd>combined shading, a combination of slope and oblique shading.</dd>
</dl><dl> 
<dt><b>-multidirectional</b></dt> 
<dd>multidirectional shading, a combination of hillshading illuminated from 225 deg, 270 deg, 315 deg, and 360 deg azimuth.</dd>
</dl><dl> 
<dt><b>-igor</b></dt> 
<dd>shading which tries to minimize effects on other map features beneath. Can't be used with -alt option. <p>Added in version 3.0.</p>  </dd>
</dl><p>Multidirectional hillshading applies the formula of <i>http://pubs.usgs.gov/of/1992/of92-422/of92-422.pdf</i>.</p>
<p>Igor's hillshading uses formula from Maperitive <i>http://maperitive.net/docs/Commands/GenerateReliefImageIgor.html</i>.</p> <h3>slope</h3>
<p>This command will take a DEM raster and output a 32-bit float raster with slope values. You have the option of specifying the type of slope value you want: degrees or percent slope. In cases where the horizontal units differ from the vertical units, you can also supply a scaling factor.</p>
<p>The value <i>-9999</i> is used as the output nodata value.</p>
<p>The following specific options are available :</p> <dl> 
<dt><b>-alg Horn|ZevenbergenThorne</b></dt> 
<dd>The literature suggests Zevenbergen &amp; Thorne to be more suited to smooth landscapes, whereas Horn's formula to perform better on rougher terrain.</dd>
</dl><dl> 
<dt><b>-p</b></dt> 
<dd>If specified, the slope will be expressed as percent slope. Otherwise, it is expressed as degrees</dd>
</dl><dl> 
<dt><b>-s &lt;scale&gt;</b></dt> 
<dd>Ratio of vertical units to horizontal units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet). <p>Starting with GDAL 3.11, if none of <i>-scale</i>, <i>-xscale</i> and <i>-yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdaldem</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>The effect of this option is the same as specifying <i>-xscale</i> and <i>-yscale</i> with the same value as <i>-scale</i>. <i>-scale</i> is mutually exclusive with <i>-xscale</i> and <i>-yscale</i></p> </dd>
</dl><dl> 
<dt><b>-xscale &lt;scale&gt;</b></dt> 
<dd>Added in version 3.11.  <p>Ratio of vertical units to horizontal X axis units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet).</p> <p>Starting with GDAL 3.11, if none of <i>-scale</i>, <i>-xscale</i> and <i>-yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdaldem</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>If <i>-xscale</i> is specified, <i>-yscale</i> must also be specified.</p> </dd>
</dl><dl> 
<dt><b>-yscale &lt;scale&gt;</b></dt> 
<dd>Added in version 3.11.  <p>Ratio of vertical units to horizontal Y axis units. If the horizontal unit of the source DEM is degrees (e.g Lat/Long WGS84 projection), you can use scale=111120 if the vertical units are meters (or scale=370400 if they are in feet)</p> <p>Starting with GDAL 3.11, if none of <i>-scale</i>, <i>-xscale</i> and <i>-yscale</i> are specified, and the CRS is a geographic or projected CRS, <b>gdaldem</b> will automatically determine the appropriate ratio from the units of the CRS, as well as the potential value of the units of the raster band (as returned by <i>GDALRasterBand::GetUnitType()</i>, if it is metre, foot international or US survey foot). Note that for geographic CRS, the result for source datasets at high latitudes may be incorrect, and prior reprojection to a polar projection might be needed.</p> <p>If <i>-yscale</i> is specified, <i>-xscale</i> must also be specified.</p> </dd>
</dl><h3>aspect</h3>
<p>This command outputs a 32-bit float raster with values between 0° and 360° representing the azimuth that slopes are facing. The definition of the azimuth is such that : 0° means that the slope is facing the North, 90° it's facing the East, 180° it's facing the South and 270° it's facing the West (provided that the top of your input raster is north oriented). The aspect value -9999 is used as the nodata value to indicate undefined aspect in flat areas with slope=0.</p>
<p>The following specifics options are available :</p> <dl> 
<dt><b>-alg Horn|ZevenbergenThorne</b></dt> 
<dd>The literature suggests Zevenbergen &amp; Thorne to be more suited to smooth landscapes, whereas Horn's formula to perform better on rougher terrain.</dd>
</dl><dl> 
<dt><b>-trigonometric</b></dt> 
<dd>Return trigonometric angle instead of azimuth. Thus 0° means East, 90° North, 180° West, 270° South.</dd>
</dl><dl> 
<dt><b>-zero_for_flat</b></dt> 
<dd>Return 0 for flat areas with slope=0, instead of -9999.</dd>
</dl><p>By using those 2 options, the aspect returned by gdaldem aspect should be identical to the one of GRASS r.slope.aspect. Otherwise, it's identical to the one of Matthew Perry's <b>aspect.cpp</b> utility.</p> <h3>color-relief</h3>
<p>This command outputs a 3-band (RGB) or 4-band (RGBA) raster with values are computed from the elevation and a text-based color configuration file, containing the association between various elevation values and the corresponding wished color. By default, the colors between the given elevation values are blended smoothly and the result is a nice colorized DEM. The -exact_color_entry or -nearest_color_entry options can be used to avoid that linear interpolation for values that don't match an index of the color configuration file.</p>
<p>The following specifics options are available :</p> <dl> 
<dt><b>color_text_file</b></dt> 
<dd>Text-based color configuration file</dd>
</dl><dl> 
<dt><b>-alpha</b></dt> 
<dd>Add an alpha channel to the output raster</dd>
</dl><dl> 
<dt><b>-exact_color_entry</b></dt> 
<dd>Use strict matching when searching in the color configuration file. If none matching color entry is found, the &quot;0,0,0,0&quot; RGBA quadruplet will be used</dd>
</dl><dl> 
<dt><b>-nearest_color_entry</b></dt> 
<dd>Use the RGBA quadruplet corresponding to the closest entry in the color configuration file.</dd>
</dl><p>The color-relief mode is the only mode that supports VRT as output format. In that case, it will translate the color configuration file into appropriate LUT elements. Note that elevations specified as percentage will be translated as absolute values, which must be taken into account when the statistics of the source raster differ from the one that was used when building the VRT.</p>
<p>The text-based color configuration file generally contains 4 columns per line: the elevation value and the corresponding Red, Green, Blue component (between 0 and 255). The elevation value can be any floating point value, or the nv keyword for the nodata value. The elevation can also be expressed as a percentage: 0% being the minimum value found in the raster, 100% the maximum value.</p>
<p>An extra column can be optionally added for the alpha component. If it is not specified, full opacity (255) is assumed.</p>
<p>Various field separators are accepted: comma, tabulation, spaces, ':'.</p>
<p>Common colors used by GRASS can also be specified by using their name, instead of the RGB triplet. The supported list is: white, black, red, green, blue, yellow, magenta, cyan, aqua, grey/gray, orange, brown, purple/violet and indigo.</p> <p>GMT <b>.cpt</b> palette files are also supported (COLOR_MODEL = RGB only).</p><p>Note: the syntax of the color configuration file is derived from the one supported by GRASS r.colors utility. ESRI HDR color table files (.clr) also match that syntax. The alpha component and the support of tab and comma as separators are GDAL specific extensions.</p>
<p>For example:</p> 
<pre>3500   white
2500   235:220:175
50%   190 185 135
700    240 250 150
0      50  180  50
nv     0   0   0   0
</pre>
<p>To implement a &quot;round to the floor value&quot; mode, the elevation value can be duplicate with a new value being slightly above the threshold. For example to have red in [0,10], green in ]10,20] and blue in ]20,30]:</p> 
<pre>0       red
10      red
10.001  green
20      green
20.001  blue
30      blue
</pre>
<h3>TRI</h3>
<p>This command outputs a single-band raster with values computed from the elevation. <i>TRI</i> stands for Terrain Ruggedness Index, which measures the difference between a central pixel and its surrounding cells.</p>
<p>The value -9999 is used as the output nodata value.</p>
<p>The following option is available:</p> <dl> 
<dt><b>-alg Wilson|Riley</b></dt> 
<dd>Starting with GDAL 3.3, the Riley algorithm (see Riley, S.J., De Gloria, S.D., Elliot, R. (1999): A Terrain Ruggedness that Quantifies Topographic Heterogeneity. Intermountain Journal of Science, Vol.5, No.1-4, pp.23-27) is available and the new default value. This algorithm uses the square root of the sum of the square of the difference between a central pixel and its surrounding cells. This is recommended for terrestrial use cases. <p>The Wilson (see Wilson et al 2007, Marine Geodesy 30:3-35) algorithm uses the mean difference between a central pixel and its surrounding cells. This is recommended for bathymetric use cases.</p> </dd>
</dl><h3>TPI</h3>
<p>This command outputs a single-band raster with values computed from the elevation. <i>TPI</i> stands for Topographic Position Index, which is defined as the difference between a central pixel and the mean of its surrounding cells (see Wilson et al 2007, Marine Geodesy 30:3-35).</p>
<p>The value -9999 is used as the output nodata value.</p>
<p>There are no specific options.</p> <h3>roughness</h3>
<p>This command outputs a single-band raster with values computed from the elevation. Roughness is the largest inter-cell difference of a central pixel and its surrounding cell, as defined in Wilson et al (2007, Marine Geodesy 30:3-35).</p>
<p>The value -9999 is used as the output nodata value.</p>
<p>There are no specific options.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALDEMProcessing()</i>.</p> <h2>AUTHORS</h2>
<p>Matthew Perry <i>perrygeo@gmail.com</i>, Even Rouault <i>even.rouault@spatialys.com</i>, Howard Butler <i>hobu.inc@gmail.com</i>, Chris Yesson <i>chris.yesson@ioz.ac.uk</i></p>
<p>Derived from code by Michael Shapiro, Olga Waupotitsch, Marjorie Larson, Jim Westervelt: U.S. Army CERL, 1993. GRASS 4.1 Reference Manual. U.S. Army Corps of Engineers, Construction Engineering Research Laboratories, Champaign, Illinois, 1-425.</p> <h2>SEE ALSO</h2>
<p>Documentation of related GRASS utilities:</p>
<p><i>https://grass.osgeo.org/grass84/manuals/r.slope.aspect.html</i></p>
<p><i>https://grass.osgeo.org/grass84/manuals/r.relief.html</i></p>
<p><i>https://grass.osgeo.org/grass84/manuals/r.colors.html</i></p> <h2>AUTHOR</h2>
<p>Matthew Perry &lt;perrygeo@gmail.com&gt;, Even Rouault &lt;even.rouault@spatialys.com&gt;, Howard Butler &lt;hobu.inc@gmail.com&gt;, Chris Yesson &lt;chris.yesson@ioz.ac.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

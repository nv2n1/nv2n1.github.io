---
title: "gdal-raster-edit(1)"
name: "gdal-raster-edit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-edit/"
description: "gdal-raster-edit – Edit in place a raster dataset"
---

<p>gdal-raster-edit – Edit in place a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster edit [OPTIONS] &lt;DATASET&gt;
Edit a raster dataset.
Positional arguments:
  --dataset &lt;DATASET&gt;                                         Dataset (to be updated in-place, unless --auxiliary) [required] [not available in pipelines]
Common Options:
  -h, --help                                                  Display help message and exit
  --json-usage                                                Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                                      Configuration option [may be repeated]
  -q, --quiet                                                 Quiet mode (no progress bar or warning message) [not available in pipelines]
Options:
  --auxiliary                                                 Ask for an auxiliary .aux.xml file to be edited [not available in pipelines]
  -b, --band &lt;BAND&gt;                                           Active band (1-based index)
  --crs &lt;CRS&gt;                                                 Override CRS (without reprojection)
  --bbox &lt;BBOX&gt;                                               Bounding box as xmin,ymin,xmax,ymax
  --nodata &lt;NODATA&gt;                                           Assign a specified nodata value to output bands ('none', numeric value, 'nan', 'inf', '-inf')
  --color-interpretation &lt;[all|&lt;BAND&gt;=]&lt;COLOR-INTEPRETATION&gt;  Set band color interpretation [may be repeated]
  --color-map &lt;COLOR-MAP&gt;                                     Color map filename
                                                              Mutually exclusive with --unset-color-table
  --scale &lt;[&lt;BAND&gt;=]&lt;SCALE&gt;                                   Override band scale factor [may be repeated]
  --offset &lt;[&lt;BAND&gt;=]&lt;OFFSET&gt;                                 Override band offset constant [may be repeated]
  --metadata &lt;KEY&gt;=&lt;VALUE&gt;                                    Add/update dataset metadata item [may be repeated]
  --unset-color-table                                         Unset color table on 1st band or the one specified with --band
                                                              Mutually exclusive with --color-map
  --unset-metadata &lt;KEY&gt;                                      Remove dataset metadata item(s) [may be repeated]
  --unset-metadata-domain &lt;DOMAIN&gt;                            Remove dataset metadata domain(s) [may be repeated]
  --gcp &lt;GCP&gt;                                                 Add ground control point, formatted as pixel,line,easting,northing[,elevation], or @filename [may be repeated]
  --stats                                                     Compute statistics, using all pixels
                                                              Mutually exclusive with --approx-stats
  --approx-stats                                              Compute statistics, using a subset of pixels
                                                              Mutually exclusive with --stats
  --hist                                                      Compute histogram
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                           Open options [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster edit</b> can be used to edit a raster dataset.</p>
<p>This subcommand is also available as a potential step of <i>gdal raster pipeline</i></p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>--approx-stats</b></dt> 
<dd>Compute raster band statistics for all bands. They may be computed based on overviews or a subset of all tiles. Useful if you are in a hurry and don't need precise stats. <p><b>NOTE:</b></p> </dd>
</dl> <p>This option is not available when the command is part of a pipeline.</p><dl> 
<dt><b>--auxiliary</b></dt> 
<dd>Force opening the dataset in read-only mode. For drivers that implement the Persistent Auxiliary Metadata (PAM) mechanism, changes will be saved in an auxiliary side car file of extension <b>.aux.xml</b>.</dd>
</dl><dl> 
<dt><b>-b, --band &lt;BAND&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Index (starting at 1) of the band to which the following options apply: <i>--color-map</i>, <i>--unset-color-table</i>. Defaults to one if not specified.</p> </dd>
</dl><dl> 
<dt><b>--bbox &lt;xmin&gt;,&lt;ymin&gt;,&lt;xmax&gt;,ymax&gt;</b></dt> 
<dd>Override the spatial bounding box, in CRS units, without reprojecting or subsetting. 'x' is longitude values for geographic CRS and easting for projected CRS. 'y' is latitude values for geographic CRS and northing for projected CRS.</dd>
</dl><dl> 
<dt><b>--color-map &lt;COLOR-MAP&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Color map filename containing the association between various raster values and the corresponding wished color to set on the first band, or the one specified by <i>--band</i>. This can be either a GDAL dataset with a color table attached to its first band or a text-based color configuration</p> <p>The text-based color configuration file generally contains 4 columns per line: the raster value and the corresponding Red, Green, Blue component (between 0 and 255). The raster value mus be an integer value between 0 and 65535. The raster value can also be expressed as a percentage: 0% being the minimum value found in the raster, 100% the maximum value.</p> <p>An extra column can be optionally added for the alpha component. If it is not specified, full opacity (255) is assumed.</p> <p>Various field separators are accepted: comma, tabulation, spaces, ':'.</p> <p>Common colors used by GRASS can also be specified by using their name, instead of the RGB triplet. The supported list is: white, black, red, green, blue, yellow, magenta, cyan, aqua, grey/gray, orange, brown, purple/violet and indigo.</p> </dd>
</dl> <p>GMT <b>.cpt</b> palette files are also supported (COLOR_MODEL = RGB only).</p><p>Note: the syntax of the color configuration file is derived from the one supported by GRASS r.colors utility. ESRI HDR color table files (.clr) also match that syntax. The alpha component and the support of tab and comma as separators are GDAL specific extensions.</p>
<p>For example:</p> 
<pre>3500   white
2500   235:220:175
50%   190 185 135
700    240 250 150
0      50  180  50
</pre>
<dl> 
<dt><b>--crs &lt;CRS&gt;</b></dt> 
<dd>Override CRS, without reprojecting. <p>The coordinate reference systems that can be passed are anything supported by the <i>OGRSpatialReference::SetFromUserInput()</i> call, which includes EPSG Projected, Geographic or Compound CRS (i.e. EPSG:4296), a well known text (WKT) CRS definition, PROJ.4 declarations, or the name of a .prj file containing a WKT CRS definition.</p> <p><b>null</b> or <b>none</b> can be specified to unset an existing CRS.</p> <p>Note that the spatial extent is also left unchanged.</p> </dd>
</dl><dl> 
<dt><b>--dataset &lt;DATASET&gt;</b></dt> 
<dd>Dataset name, to be updated in-place, unless <i>--auxiliary</i> is set. Required.</dd>
</dl><dl> 
<dt><b>--gcp &lt;GCP&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Set ground control point(s), replacing any existing GCPs. Each GCP must be formatted as a string &quot;pixel,line,easting,northing&quot; or &quot;pixel,line,easting,northing,elevation&quot;. Each GCP must be specified with a <b>--gcp</b> argument.</p> <p>It is also possible to provide a single <b>--gcp</b> argument whose value is the filename of a vector dataset, prefixed with <i>@</i>. This dataset must have a single layer with the following required fields <b>column</b>, <b>line</b>, <b>x</b>, <b>y</b>, and optionally <b>id</b>, <b>info</b> and <b>z</b>.</p> </dd>
</dl><dl> 
<dt><b>--hist</b></dt> 
<dd>Compute histogram information for all bands. <p><b>NOTE:</b></p> </dd>
</dl> <p>This option is not available when the command is part of a pipeline.</p><dl> 
<dt><b>--color-interpretation [all|&lt;BAND&gt;=]&lt;COLOR-INTERPRETATION&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Set band color interpretation. May be repeated.</p> <p><b>&lt;COLOR-INTERPRETATION&gt;</b> is one of <b>red</b>, <b>green</b>, <b>blue</b>, <b>alpha</b>, <b>gray</b>, <b>undefined</b>, <b>pan</b>, <b>coastal</b>, <b>rededge</b>, <b>nir</b>, <b>swir</b>, <b>mwir</b> or <b>lwir</b>.</p> <p>Several syntaxes are supported:</p> </dd>
</dl> <ul> <li>specifying <b>all=&lt;COLOR-INTERPRETATION&gt;</b>: set the color interpretation on all bands.</li> <li>specifying as many <b>&lt;COLOR-INTERPRETATION&gt;</b> as there are bands, starting from band 1 to the last band.</li> <li>specifying the color interpretation on a subset of bands with <b>&lt;BAND&gt;=&lt;COLOR-INTERPRETATION&gt;</b> where band is the band number starting at 1.</li>
</ul>
<dl> 
<dt><b>--scale [&lt;BAND&gt;=]&lt;SCALE&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Set band scale factor. May be repeated.</p> <p>Several syntaxes are supported:</p> </dd>
</dl> <ul> <li>specifying one single <b>&lt;SCALE&gt;</b>: set the scale on all bands.</li> <li>specifying as many <b>&lt;SCALE&gt;</b> as there are bands, starting from band 1 to the last band.</li> <li>specifying the scale on a subset of bands with <b>&lt;BAND&gt;=&lt;SCALE&gt;</b> where band is the band number starting at 1.</li>
</ul>
<dl> 
<dt><b>--offset [&lt;BAND&gt;=]&lt;OFFSET&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Set band offset constant. May be repeated.</p> <p>Several syntaxes are supported:</p> </dd>
</dl> <ul> <li>specifying one single <b>&lt;OFFSET&gt;</b>: set the offset on all bands.</li> <li>specifying as many <b>&lt;OFFSET&gt;</b> as there are bands, starting from band 1 to the last band.</li> <li>specifying the offset on a subset of bands with <b>&lt;BAND&gt;=&lt;OFFSET&gt;</b> where band is the band number starting at 1.</li>
</ul>
<dl> 
<dt><b>--metadata &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Add/update metadata item, at the dataset level. May be repeated.</dd>
</dl><dl> 
<dt><b>--nodata &lt;value&gt;</b></dt> 
<dd>Override nodata value. <p><b>null</b> or <b>none</b> can be specified to unset an existing nodata value.</p> </dd>
</dl><dl> 
<dt><b>--stats</b></dt> 
<dd>Compute raster band statistics for all bands.</dd>
</dl><dl> 
<dt><b>--unset-color-table</b></dt> 
<dd>Added in version 3.13.  <p>Remove the color table associated to the first band, or the one specified by <i>--band</i>.</p> </dd>
</dl><dl> 
<dt><b>--unset-metadata &lt;KEY&gt;</b></dt> 
<dd>Remove metadata item, at the dataset level. May be repeated.</dd>
</dl><dl> 
<dt><b>--unset-metadata-domain &lt;DOMAIN&gt;</b></dt> 
<dd>Added in version 3.12.  <p>Remove metadata domain, at the dataset level. May be repeated.</p> </dd>
</dl><h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Override (without reprojecting) the CRS of a dataset</h3> 
<pre>$ gdal raster edit --crs=EPSG:32632 my.tif
</pre>
<h3>Example 2: Override (without reprojecting or subsetting) the bounding box of a dataset</h3> 
<pre>$ gdal raster edit --bbox=2,49,3,50 my.tif
</pre>
<h3>Example 3: Add a metadata item</h3> 
<pre>$ gdal raster edit --metadata AUTHOR=EvenR my.tif
</pre>
<h3>Example 4: Remove a metadata item</h3> 
<pre>$ gdal raster edit --unset-metadata AUTHOR my.tif
</pre>
<h3>Example 5: Add 2 ground control point (GCP) for (column=0,line=0,X=2,Y=49) and (column=50,line=100,X=3,Y=48)</h3> 
<pre>$ gdal raster edit --gcp 0,0,2,49 --gcp 50,100,3,48 my.tif
</pre>
<h3>Example 6: Add ground control point (GCP) from gcps.csv, that must have fields named column, line, x and y.</h3> 
<pre>$ gdal raster edit --gcp @gcps.csv my.tif
</pre>
<h3>Example 7: Set red, green, blue, NIR color interpretation to a 4-band dataset</h3> 
<pre>$ gdal raster edit --color-interpretation red,green,blue,nir 4band.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

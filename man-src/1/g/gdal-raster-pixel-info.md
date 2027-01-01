---
title: "gdal-raster-pixel-info(1)"
name: "gdal-raster-pixel-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal-raster-pixel-info/"
description: "gdal-raster-pixel-info – Return information on a pixel of a raster dataset"
---

<p>gdal-raster-pixel-info – Return information on a pixel of a raster dataset</p>
<p>Added in version 3.11.</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: gdal raster pixel-info [OPTIONS] &lt;INPUT&gt; [&lt;column,line&gt; or &lt;X,Y&gt;]
Return information on a pixel of a raster dataset.
Positional arguments:
  -i, --dataset, --input &lt;INPUT&gt;                       Input raster datasets [required]
  -p, --pos, --position &lt;column,line&gt; or &lt;X,Y&gt;         Pixel position [may be repeated]
                                                       Mutually exclusive with --position-dataset
Common Options:
  -h, --help                                           Display help message and exit
  --json-usage                                         Display usage as JSON document and exit
  --config &lt;KEY&gt;=&lt;VALUE&gt;                               Configuration option [may be repeated]
Options:
  -f, --of, --format, --output-format &lt;OUTPUT-FORMAT&gt;  Output format (default is 'GeoJSON' if 'position-dataset' not specified) [not available in pipelines]
  --position-dataset &lt;POSITION-DATASET&gt;                Vector dataset with coordinates
                                                       Mutually exclusive with --position
  -l, --layer, --input-layer &lt;INPUT-LAYER&gt;             Input layer name
  -o, --output &lt;OUTPUT&gt;                                Output vector dataset (created by algorithm)
  --co, --creation-option &lt;KEY&gt;=&lt;VALUE&gt;                Creation option [may be repeated] [not available in pipelines]
  --lco, --layer-creation-option &lt;KEY&gt;=&lt;VALUE&gt;         Layer creation option [may be repeated] [not available in pipelines]
  --overwrite                                          Whether overwriting existing output dataset is allowed [not available in pipelines]
  -b, --band &lt;BAND&gt;                                    Input band(s) (1-based index) [may be repeated]
  --overview &lt;OVERVIEW&gt;                                Which overview level of source file must be used
  --position-crs &lt;POSITION-CRS&gt;                        CRS of position (default is 'pixel' if 'position-dataset' not specified)
  -r, --resampling &lt;RESAMPLING&gt;                        Resampling algorithm for interpolation. RESAMPLING=nearest|bilinear|cubic|cubicspline (default: nearest)
  --promote-pixel-value-to-z                           Whether to set the pixel value as Z component of GeoJSON geometry
  --include-field &lt;INCLUDE-FIELD&gt;                      Fields from coordinate dataset to include in output (special values: ALL and NONE) (default: ALL) [may be repeated]
Advanced Options:
  --oo, --open-option &lt;KEY&gt;=&lt;VALUE&gt;                    Open options [may be repeated] [not available in pipelines]
  --if, --input-format &lt;INPUT-FORMAT&gt;                  Input formats [may be repeated] [not available in pipelines]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal raster pixel-info</b> provide a mechanism to query information about a pixel given its location in one of a variety of coordinate systems.</p>
<p>The following items will be reported (when known):</p> <ul> <li>Input coordinates</li> <li>Input coordinates converted to column, line</li> <li>Pixel value per selected band(s), with unscaled value</li> <li>For VRT files, which file(s) contribute to the pixel value (only for GeoJSON output)</li>
</ul><p>There are 3 possible ways of providing input location(s):</p> <ul> <li>from input stream, with a &quot;X Y&quot; pair per line, potentially followed by other text.</li> <li>though the <i>--position</i> argument.</li> <li>through a GDAL vector dataset through the <i>--position-dataset</i> argument.</li>
</ul><p>There are 2 possibilities of outputting pixel information:</p> <ul> <li>either on the output stream as CSV or GeoJSON (default to GeoJSON)</li> <li>or as a GDAL vector dataset whose name is specified with the <i>--output</i> argument.</li>
</ul><p>Since GDAL 3.13, this algorithm can be part of a <i>gdal pipeline</i>. In that case, only reading coordinates from a GDAL vector dataset and outputting results to one is supported.</p>
<p>Added in version 3.13.</p>
 <h2>GDALG OUTPUT (ON-THE-FLY / STREAMED DATASET)</h2>
<p>This program supports serializing the command line as a JSON file using the <b>GDALG</b> output format. The resulting file can then be opened as a vector dataset using the <i>GDALG: GDAL Streamed Algorithm</i> driver, and apply the specified pipeline in a on-the-fly / streamed way.</p>
<p><b>NOTE:</b></p> <p>However this algorithm is not natively streaming compatible. Consequently a in-memory temporary dataset will be generated, which may cause significant processing time at opening.</p><p>The following options are available:</p> <h2>PROGRAM-SPECIFIC OPTIONS</h2> <dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Selects a band to query. Multiple bands can be listed. By default all bands are queried.</dd>
</dl><dl> 
<dt><b>-f, --of, --format, --output-format &lt;FORMAT&gt;</b></dt> 
<dd>Which vector output format to use. <p>When <i>--output</i> is not specified, <b>csv</b> or <b>geojson</b> are the only two supported choices, with <b>geojson</b> being the default. Otherwise, any GDAL-supported vector format with write capabilities is supported.</p> </dd>
</dl><dl> 
<dt><b>--position-dataset &lt;COORDINATE-DATASET&gt;</b></dt> 
<dd>Added in version 3.13.  <p>GDAL-compatible vector dataset from which input coordinates are read. If the input feature has a point geometry, its location is used to query the raster. For other geometry types, the centroid is used. To read all pixel values for non-point geometries, use <i>gdal raster zonal-stats</i>. By default, all attribute fields are copied to the output.</p> <p>If the <i>--position-crs</i> argument is specified, the coordinates of the point are interpreted according to the value of that argument.</p> <p>Otherwise, if the input vector layer has a CRS, coordinates are assumed to be expressed in it.</p> <p>Otherwise, coordinates are assumed to be in the CRS raster dataset if it has a CRS.</p> <p>Otherwise, coordinates are assumed to be expressed in the column,line raster space.</p> </dd>
</dl><dl> 
<dt><b>-l, --layer, --input-layer &lt;INPUT-LAYER&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Input layer name of the dataset specified with <i>--position-dataset</i> to use.</p> </dd>
</dl><dl> 
<dt><b>-o, --output &lt;OUTPUT&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Output vector dataset (created by algorithm)</p> </dd>
</dl><dl> 
<dt><b>--include-field &lt;FIELD&gt;</b></dt> 
<dd>Added in version 3.13.  <p>Name of the field(s) from <i>--position-dataset</i> to include into the output. By default, all fields are included (which corresponds to special value <b>ALL</b>). Special value <b>NONE</b> can be used to mean that no field from the position dataset must be included in the output.</p> </dd>
</dl><dl> 
<dt><b>--ovr, --overview &lt;index&gt;</b></dt> 
<dd>Query the (overview_level)th overview (overview_level=0 is the 1st overview), instead of the base band. Note that the x,y location (if the coordinate system is pixel/line) must still be given with respect to the base band.</dd>
</dl><dl> 
<dt><b>-p, --pos, --position &lt;column,line&gt; or &lt;X,Y&gt;</b></dt> 
<dd>Required, if <i>--position-dataset</i> is not specified and no content is provided through the input stream. <p>This can be specified either as an option, a positional value after the dataset name, or when called from <b>gdal</b>, as (space separated) values provided on the standard input.</p> <p>By default, when <i>--position-crs</i> is not specified, or set to <b>pixel</b>, this is a column, line tuple (possibly with fractional part). If <i>--position-crs</i> is set to <b>dataset</b>, this is a georeferenced coordinate expressed in the CRS of the dataset. If <i>--position-crs</i> is specified to a CRS definition, this is a georeferenced coordinate expressed in this CRS.</p> <p>X means always longitude or easting, Y means always latitude or northing.</p> <p>Several x,y tuples may be specified.</p> </dd>
</dl><dl> 
<dt><b>--position-crs pixel|dataset|&lt;crs-def&gt;</b></dt> 
<dd>CRS of position, or one of two following special values:</dd>
</dl> <ul> <li><b>pixel</b> means that the position is set as column, line (default)</li> <li><b>dataset</b> means that the position is a georeferenced coordinate expressed in the CRS of the dataset.</li>
</ul>
<dl> 
<dt><b>--promote-pixel-value-to-z</b></dt> 
<dd>Added in version 3.13.  <p>Whether to set the pixel value as Z component of GeoJSON geometry. Only applies if a single band is selected, and for GeoJSON output format.</p> </dd>
</dl><dl> 
<dt><b>-r, --resampling nearest|bilinear|cubic|cubicspline</b></dt> 
<dd>Select a sampling algorithm. The default is <b>nearest</b>. <p>The available methods are:</p> </dd>
</dl> <ul> <li><b>nearest</b> applies a nearest neighbour.</li> <li><b>bilinear</b> applies a bilinear convolution kernel.</li> <li><b>cubic</b> applies a cubic convolution kernel.</li> <li><b>cubicspline</b> applies a B-Spline convolution kernel.</li>
</ul>
<h2>STANDARD OPTIONS</h2> <dl> 
<dt><b>--oo, --open-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset open option (format specific). <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--if, --input-format &lt;format&gt;</b></dt> 
<dd>Format/driver name to be attempted to open the input file(s). It is generally not necessary to specify it, but it can be used to skip automatic driver detection, when it fails to select the appropriate driver. This option can be repeated several times to specify several candidate drivers. Note that it does not force those drivers to open the dataset. In particular, some drivers have requirements on file extensions. <p>May be repeated.</p> </dd>
</dl><dl> 
<dt><b>--co, --creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>May be repeated.</p> <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>--lco, --layer-creation-option &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional layer creation options that can be used to control particulars about the layer created. For instance, the GeoPackage driver supports layer creation options to control the feature identifier or geometry column name, setting the identifier or description, etc. <p>May be repeated.</p> <p>The layer creation options available vary by format driver, and some simple formats have no layer creation options at all. A list of options supported for a format can be listed with the <i>--formats</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Vector drivers</i> format specific documentation for legal creation options for each format.</p> <p>Note that layer creation options are different from dataset creation options.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow program to overwrite existing target file or dataset. Otherwise, by default, <b>gdal</b> errors out if the target file or dataset already exists.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1: Reporting on pixel column=5, line=10 on the file byte.tif</h3> 
<pre>$ gdal raster pixel-info byte.tif 5 10
{
  &quot;type&quot;:&quot;FeatureCollection&quot;,
  &quot;crs&quot;:{
    &quot;type&quot;:&quot;name&quot;,
    &quot;properties&quot;:{
      &quot;name&quot;:&quot;urn:ogc:def:crs:EPSG::26711&quot;
    }
  },
  &quot;features&quot;:[
    {
      &quot;type&quot;:&quot;Feature&quot;,
      &quot;properties&quot;:{
        &quot;input_coordinate&quot;:[
          5.0,
          10.0
        ],
        &quot;column&quot;:5.0,
        &quot;line&quot;:10.0,
        &quot;bands&quot;:[
          {
            &quot;band_number&quot;:1,
            &quot;raw_value&quot;:132,
            &quot;unscaled_value&quot;:132.0
          }
        ]
      },
      &quot;geometry&quot;:{
        &quot;type&quot;:&quot;Point&quot;,
        &quot;coordinates&quot;:[
          441020.0,
          3750720.0
        ]
      }
    }
  ]
}
</pre>
<h3>Example 2: Reporting on point at UTM 11N coordinates easting=441320 and northing=3750720 on the file byte.tif</h3> 
<pre>$ gdal raster pixel-info --position-crs=dataset byte.tif 441320 3750720
{
  &quot;type&quot;:&quot;FeatureCollection&quot;,
  &quot;crs&quot;:{
    &quot;type&quot;:&quot;name&quot;,
    &quot;properties&quot;:{
      &quot;name&quot;:&quot;urn:ogc:def:crs:EPSG::26711&quot;
    }
  },
  &quot;features&quot;:[
    {
      &quot;type&quot;:&quot;Feature&quot;,
      &quot;properties&quot;:{
        &quot;input_coordinate&quot;:[
          441320.0,
          3750720.0
        ],
        &quot;column&quot;:10.0,
        &quot;line&quot;:10.0,
        &quot;bands&quot;:[
          {
            &quot;band_number&quot;:1,
            &quot;raw_value&quot;:115,
            &quot;unscaled_value&quot;:115.0
          }
        ]
      },
      &quot;geometry&quot;:{
        &quot;type&quot;:&quot;Point&quot;,
        &quot;coordinates&quot;:[
          441320.0,
          3750720.0
        ]
      }
    }
  ]
}
</pre>
<h3>Example 3: Reporting on point at WGS84 coordinates longitude=-117.6355 and latitude=33.8970 on the file byte.tif, with CSV output format</h3> 
<pre>$ gdal raster pixel-info --of=csv --position-crs=WGS84 byte.tif -117.6355 33.8970
geom_x,geom_y,extra_content,column,line,band_1_raw_value,band_1_unscaled_value
-117.6355,33.897,,10.020546288988,9.98330473474925,115,115
</pre>
<h3>Example 4: Reporting on point at WGS84 coordinates provided on the standard input with longitude, latitude order.</h3> 
<pre>$ echo -117.6355 33.8970 | gdal raster pixel-info --of=csv --position-crs=WGS84 byte.tif
geom_x,geom_y,extra_content,column,line,band_1_raw_value,band_1_unscaled_value
-117.6355,33.897,,10.020546288988,9.98330473474925,115,115
</pre>
<h3>Example 5: Reading coordinates to extract from an input GeoPackage file and writing the output to a GeoPackage file</h3> 
<pre>gdal raster pixel-info --position-dataset input.gpkg --input byte.tif --output output.gpkg
</pre>
<h3>Example 6: Getting pixel values from a on-the-fly resized raster dataset from coordinates in input.gpkg.</h3> 
<pre>gdal pipeline read byte.tif ! resize --size 50%,50% -r cubic ! pixel-info input.gpkg ! write output.gpkg
</pre>
<h3>Example 7: Getting pixel values from coordinates in a piped vector dataset, using the _ placeholder dataset name</h3> 
<pre>gdal pipeline read input.gml ! swap-xy ! pixel-info --input byte.tif --position-dataset _ ! write output.gpkg
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

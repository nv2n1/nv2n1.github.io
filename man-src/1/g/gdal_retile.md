---

title: "gdal_retile(1)"
name: "gdal_retile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_retile/"
description: "gdal_retile – Retiles a set of tiles and/or build tiled pyramid levels."
---

<p>gdal_retile – Retiles a set of tiles and/or build tiled pyramid levels.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_retile [--help] [--help-general]
               [-v] [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-of &lt;out_format&gt;] [-ps &lt;pixelWidth&gt; &lt;pixelHeight&gt;]
               [-overlap &lt;val_in_pixel&gt;]
               [-ot  {Byte/Int8/Int16/UInt16/UInt32/Int32/Float32/Float64/
                       CInt16/CInt32/CFloat32/CFloat64}]'
               [ -tileIndex &lt;tileIndexName&gt; [-tileIndexField &lt;tileIndexFieldName&gt;]]
               [-csv &lt;fileName&gt; [-csvDelim &lt;delimiter&gt;]]
               [-s_srs &lt;srs_def&gt;]  [-pyramidOnly]
               [-r {near|bilinear|cubic|cubicspline|lanczos}]
               -levels &lt;numberoflevels&gt;
               [-useDirForEachRow] [-resume]
               -targetDir &lt;TileDirectory&gt; &lt;input_file&gt; &lt;input_file&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>This utility will retile a set of input tile(s). All the input tile(s) must be georeferenced in the same coordinate system and have a matching number of bands. The geotransform matrix of input tiles must not contain rotation terms.</p>
<p>Optionally pyramid levels are generated. All pyramid levels are generated from the input tiles (not from previous levels).</p>
<p>It is possible to generate shape file(s) for the tiled output.</p>
<p>If your number of input tiles exhausts the command line buffer, use the general <i>--optfile</i> option</p>
<p><b>NOTE:</b></p> <p>gdal_retile is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster tile</i> (partially equivalent).</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-targetDir &lt;directory&gt;</b></dt> 
<dd>The directory where the tile result is created. Pyramids are stored in sub-directories numbered from 1. Created tile names have a numbering schema and contain the name of the source tiles(s)</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-ot &lt;type&gt;</b></dt> 
<dd>Force the output image bands to have a specific data type supported by the driver, which may be one of the following: <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float32</b>, <b>Float64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat32</b> or <b>CFloat64</b>.</dd>
</dl><dl> 
<dt><b>-ps &lt;pixelsize_x&gt; &lt;pixelsize_y&gt;</b></dt> 
<dd>Pixel size to be used for the output file. If not specified, 256 x 256 is the default</dd>
</dl><dl> 
<dt><b>-overlap &lt;val_in_pixel&gt;</b></dt> 
<dd>Overlap in pixels between consecutive tiles. If not specified, 0 is the default</dd>
</dl><dl> 
<dt><b>-levels &lt;numberOfLevels&gt;</b></dt> 
<dd>Number of pyramids levels to build.</dd>
</dl><dl> 
<dt><b>-v</b></dt> 
<dd>Generate verbose output of tile operations as they are done.</dd>
</dl><dl> 
<dt><b>-pyramidOnly</b></dt> 
<dd>No retiling, build only the pyramids</dd>
</dl><dl> 
<dt><b>-r &lt;algorithm&gt;</b></dt> 
<dd>Resampling algorithm, default is near</dd>
</dl><dl> 
<dt><b>-s_srs &lt;srs_def&gt;</b></dt> 
<dd>Source spatial reference to use. The coordinate systems that can be passed are anything supported by the OGRSpatialReference.SetFromUserInput() call, which includes EPSG, PCS, and GCSes (i.e. EPSG:4296), PROJ.4 declarations (as above), or the name of a .prj file containing well known text. If no srs_def is given, the srs_def of the source tiles is used (if there is any). The srs_def will be propagated to created tiles (if possible) and to the optional shape file(s)</dd>
</dl><dl> 
<dt><b>-tileIndex &lt;tileIndexName&gt;</b></dt> 
<dd>The name of shape file containing the result tile(s) index</dd>
</dl><dl> 
<dt><b>-tileIndexField &lt;tileIndexFieldName&gt;</b></dt> 
<dd>The name of the attribute containing the tile name</dd>
</dl><dl> 
<dt><b>-csv &lt;csvFileName&gt;</b></dt> 
<dd>The name of the csv file containing the tile(s) georeferencing information. The file contains 5 columns: tilename,minx,maxx,miny,maxy</dd>
</dl><dl> 
<dt><b>-csvDelim &lt;column delimiter&gt;</b></dt> 
<dd>The column delimiter used in the CSV file, default value is a semicolon &quot;;&quot;</dd>
</dl><dl> 
<dt><b>-useDirForEachRow</b></dt> 
<dd>Normally the tiles of the base image are stored as described in <i>-targetDir</i>. For large images, some file systems have performance problems if the number of files in a directory is too big, causing gdal_retile not to finish in reasonable time. Using this parameter creates a different output structure. The tiles of the base image are stored in a sub-directory called 0, the pyramids in sub-directories numbered 1,2,.... Within each of these directories another level of sub-directories is created, numbered from 0...n, depending of how many tile rows are needed for each level. Finally, a directory contains only the tiles for one row for a specific level. For large images a performance improvement of a factor N could be achieved.</dd>
</dl><dl> 
<dt><b>-resume</b></dt> 
<dd>Resume mode. Generate only missing files.</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>AUTHOR</h2>
<p>Christian Mueller &lt;christian.mueller@nvoe.at&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

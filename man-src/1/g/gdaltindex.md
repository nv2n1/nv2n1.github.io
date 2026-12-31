---

title: "gdaltindex(1)"
name: "gdaltindex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdaltindex/"
description: "gdaltindex – Builds a shapefile as a raster tileindex."
---

<p>gdaltindex – Builds a shapefile as a raster tileindex.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: gdaltindex [--help] [--long-usage] [--help-general]
                  [-overwrite] [-recursive] [-filename_filter &lt;val&gt;]...
                  [-min_pixel_size &lt;val&gt;] [-max_pixel_size &lt;val&gt;]
                  [-of &lt;output_format&gt;] [-tileindex &lt;field_name&gt;]
                  [-write_absolute_path] [-skip_different_projection]
                  [-t_srs &lt;srs_def&gt;] [-src_srs_name &lt;field_name&gt;]
                  [-src_srs_format {AUTO|WKT|EPSG|PROJ}] [-lyr_name &lt;name&gt;]
                  [-lco &lt;NAME&gt;=&lt;VALUE&gt;]... [-gti_filename &lt;filename&gt;]
                  [-tr &lt;xres&gt; &lt;yres&gt;] [-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;]
                  [-ot &lt;datatype&gt;] [-bandcount &lt;val&gt;] [-nodata &lt;val&gt;]...
                  [-colorinterp &lt;val&gt;]... [-mask] [-mo &lt;name&gt;=&lt;value&gt;]...
                  [-fetch_md &lt;gdal_md_name&gt; &lt;fld_name&gt; &lt;fld_type&gt;]... [--quiet]
                  &lt;index_file&gt; &lt;file_or_dir&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>This program creates an OGR-supported dataset with a record for each input raster file, an attribute containing the filename, and a polygon geometry outlining the raster. This output is suitable for use with <i>MapServer</i> as a raster tileindex, or as input for the <i>GTI</i> driver.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster index</i>.</p>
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
<dt><b>-overwrite</b></dt> 
<dd>Added in version 3.9.  <p>Overwrite the tile index if it already exists.</p> </dd>
</dl><dl> 
<dt><b>-recursive</b></dt> 
<dd>Added in version 3.9.  <p>Whether directories specified in &lt;file_or_dir&gt; should be explored recursively.</p> </dd>
</dl><dl> 
<dt><b>-filename_filter &lt;val&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Pattern that the filenames contained in directories pointed by &lt;file_or_dir&gt; should follow. '*' is a wildcard character that matches any number of any characters including none. '?' is a wildcard character that matches a single character. Comparisons are done in a case insensitive way. Several filters may be specified.</p> <p>For example :<b>-filename_filter &quot;*.tif&quot; -filename_filter &quot;*.tiff&quot;</b></p> </dd>
</dl><dl> 
<dt><b>-min_pixel_size &lt;val&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Minimum pixel size in term of geospatial extent per pixel (resolution) that a raster should have to be selected. The pixel size is evaluated after reprojection of its extent to the target SRS defined by <i>-t_srs</i>.</p> </dd>
</dl><dl> 
<dt><b>-max_pixel_size &lt;val&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Maximum pixel size in term of geospatial extent per pixel (resolution) that a raster should have to be selected. The pixel size is evaluated after reprojection of its extent to the target SRS defined by <i>-t_srs</i>.</p> </dd>
</dl><dl> 
<dt><b>-of &lt;output_format&gt;</b></dt> 
<dd>The OGR format of the output tile index file. If not specified, the format is guessed from the extension.</dd>
</dl><dl> 
<dt><b>-tileindex &lt;field_name&gt;</b></dt> 
<dd>The output field name to hold the file path/location to the indexed rasters. The default tile index field name is <b>location</b>.</dd>
</dl><dl> 
<dt><b>-write_absolute_path</b></dt> 
<dd>The absolute path to the raster files is stored in the tile index file. By default the raster filenames will be put in the file exactly as they are specified on the command line.</dd>
</dl><dl> 
<dt><b>-skip_different_projection</b></dt> 
<dd>Only files with same projection as files already inserted in the tileindex will be inserted (unless <i>-t_srs</i> is specified). Default does not check projection and accepts all inputs.</dd>
</dl><dl> 
<dt><b>-t_srs &lt;target_srs&gt;</b></dt> 
<dd>Geometries of input files will be transformed to the desired target coordinate reference system. Default creates simple rectangular polygons in the same coordinate reference system as the input rasters.</dd>
</dl><dl> 
<dt><b>-src_srs_name &lt;field_name&gt;</b></dt> 
<dd>The name of the field to store the SRS of each tile. This field name can be used as the value of the TILESRS keyword in MapServer</dd>
</dl><dl> 
<dt><b>-src_srs_format {AUTO|WKT|EPSG|PROJ}</b></dt> 
<dd>The format in which the SRS of each tile must be written. Types can be <b>AUTO</b>, <b>WKT</b>, <b>EPSG</b>, <b>PROJ</b>. This option should be used together with <i>-src_srs_format</i>.</dd>
</dl><dl> 
<dt><b>-lyr_name &lt;name&gt;</b></dt> 
<dd>Layer name to create/append to in the output tile index file.</dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Layer creation option (format specific)</p> </dd>
</dl><dl> 
<dt><b>&lt;index_file&gt;</b></dt> 
<dd>The name of the output file to create/append to. The default dataset will be created if it doesn't already exist, otherwise it will append to the existing dataset.</dd>
</dl><dl> 
<dt><b>&lt;file_or_dir&gt;</b></dt> 
<dd>The input GDAL raster files, can be multiple files separated by spaces. Wildcards may also be used. Stores the file locations in the same style as specified here, unless <i>-write_absolute_path</i> option is also used. <p>Starting with GDAL 3.9, this can also be a directory name. <i>-recursive</i> can also be used to recurse down to sub-directories.</p> <p>It is also possible to use the generic option <b>--optfile filelist.txt</b> to specify a list of source files.</p> </dd>
</dl><h2>OPTIONS SPECIFIC TO USE BY THE GDAL GTI DRIVER</h2>
<p>gdaltindex can be used to generate a tile index suitable for use by the <i>GTI</i> driver. There are two possibilities:</p> <ul> <li>either use directly a vector tile index generated by gdaltindex as the input of the GTI driver</li> <li>or generate a small XML .gti wrapper file, for easier use with non-file-based formats such as databases, or for vector formats that do not support setting layer metadata items.</li>
</ul><p>Formats that support layer metadata are for example GeoPackage (<b>-of GPKG</b>), FlatGeoBuf (<b>-of FlatGeoBuf</b>) or PostGIS (<b>-of PG</b>)</p>
<p>Setting <i>-tr</i> and <i>-ot</i> is recommended to avoid the GTI driver to have to deduce them by opening the first tile in the index. If the tiles have nodata or mask band, <i>-nodata</i> and <i>-mask</i> should also be set.</p>
<p>In a GTI context, the extent of all tiles referenced in the tile index must be expressed in a single SRS. Consequently, if input tiles may have different SRS, either <i>-t_srs</i> or <i>-skip_different_projection</i> should be specified.</p> <dl> 
<dt><b>-gti_filename &lt;name&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Filename of the XML Virtual Tile Index file to generate, that can be used as an input for the GDAL GTI / Virtual Raster Tile Index driver. This can be useful when writing the tile index in a vector format that does not support writing layer metadata items.</p> </dd>
</dl><dl> 
<dt><b>-tr &lt;xres&gt; &lt;yres&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Target resolution in SRS unit per pixel.</p> <p>Written in the XML Virtual Tile Index if <i>-gti_filename</i> is specified, or as <b>RESX</b> and <b>RESY</b> layer metadata items for formats that support layer metadata.</p> </dd>
</dl><dl> 
<dt><b>-te &lt;xmin&gt; &lt;ymin&gt; &lt;xmax&gt; &lt;ymax&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Target extent in SRS unit.</p> <p>Written in the XML Virtual Tile Index if <i>-gti_filename</i> is specified, or as <b>MINX</b>, <b>MINY</b>, <b>MAXX</b> and <b>MAXY</b> layer metadata items for formats that support layer metadata.</p> </dd>
</dl><dl> 
<dt><b>-ot &lt;datatype&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Data type of the tiles of the tile index: <b>Byte</b>, <b>Int8</b>, <b>UInt16</b>, <b>Int16</b>, <b>UInt32</b>, <b>Int32</b>, <b>UInt64</b>, <b>Int64</b>, <b>Float32</b>, <b>Float64</b>, <b>CInt16</b>, <b>CInt32</b>, <b>CFloat32</b> or <b>CFloat64</b></p> <p>Written in the XML Virtual Tile Index if <i>-gti_filename</i> is specified, or as <b>DATA_TYPE</b> layer metadata item for formats that support layer metadata.</p> </dd>
</dl><dl> 
<dt><b>-bandcount &lt;val&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Number of bands of the tiles of the tile index.</p> <p>Written in the XML Virtual Tile Index if <i>-gti_filename</i> is specified, or as <b>BAND_COUNT</b> layer metadata item for formats that support layer metadata.</p> <p>A mix of tiles with N and N+1 bands is allowed, provided that the color interpretation of the (N+1)th band is alpha. The N+1 value must be written as the band count in that situation.</p> <p>If <i>-nodata</i> or <i>-colorinterp</i> are specified and have multiple values, the band count is also inferred from that number.</p> </dd>
</dl><dl> 
<dt><b>-nodata &lt;val&gt;[,&lt;val&gt;...]</b></dt> 
<dd>Added in version 3.9.  <p>Nodata value of the tiles of the tile index.</p> <p>Written in the XML Virtual Tile Index if <i>-gti_filename</i> is specified, or as <b>NODATA</b> layer metadata item for formats that support layer metadata.</p> </dd>
</dl><dl> 
<dt><b>-colorinterp &lt;val&gt;[,&lt;val&gt;...]</b></dt> 
<dd>Added in version 3.9.  <p>Color interpretation of of the tiles of the tile index: <b>red</b>, <b>green</b>, <b>blue</b>, <b>alpha</b>, <b>gray</b>, <b>undefined</b>.</p> <p>Written in the XML Virtual Tile Index if <i>-gti_filename</i> is specified, or as <b>COLOR_INTERPRETATION</b> layer metadata item for formats that support layer metadata.</p> </dd>
</dl><dl> 
<dt><b>-mask</b></dt> 
<dd>Added in version 3.9.  <p>Whether tiles in the tile index have a mask band.</p> <p>Written in the XML Virtual Tile Index if <i>-gti_filename</i> is specified, or as <b>MASK_BAND</b> layer metadata item for formats that support layer metadata.</p> </dd>
</dl><dl> 
<dt><b>-mo &lt;KEY&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Write an arbitrary layer metadata item, for formats that support layer metadata. This option may be repeated.</p> <p><b>NOTE:</b></p> </dd>
</dl> <p>This option cannot be used together <i>-gti_filename</i></p><dl> 
<dt><b>-fetch_md &lt;gdal_md_name&gt; &lt;fld_name&gt; &lt;fld_type&gt;</b></dt> 
<dd>Added in version 3.9.  <p>Fetch a metadata item from the raster tile and write it as a field in the tile index.</p> <p>&lt;gdal_md_name&gt; should be the name of the raster metadata item. <b>{PIXEL_SIZE}</b> may be used as a special name to indicate the pixel size.</p> <p>&lt;fld_name&gt; should be the name of the field to create in the tile index.</p> <p>&lt;fld_type&gt; should be the name of the type to create. One of <b>String</b>, <b>Integer</b>, <b>Integer64</b>, <b>Real</b>, <b>Date</b>, <b>DateTime</b></p> <p>This option may be repeated.</p> <p>For example: <b>-fetch_md TIFFTAG_DATETIME creation_date DateTime</b></p> </dd>
</dl><h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Produce a shapefile (<b>doq_index.shp</b>) with a record for every image that the utility found in the <b>doq</b> folder. Each record holds information that points to the location of the image and also a bounding rectangle shape showing the bounds of the image:</p> 
<pre>gdaltindex doq_index.shp doq/*.tif
</pre>
<h3>Example 2</h3>
<p>Perform the same command as before, but now we create a GeoPackage instead of a Shapefile.</p> 
<pre>gdaltindex -of GPKG doq_index.gpkg doq/*.tif
</pre>
<h3>Example 3</h3>
<p>The <i>-t_srs</i> option can also be used to transform all input rasters into the same output projection:</p> 
<pre>gdaltindex -t_srs EPSG:4326 -src_srs_name src_srs tile_index_mixed_srs.shp *.tif
</pre>
<h3>Example 4</h3>
<p>Make a tile index from files listed in a text file, with metadata suitable for use by the GDAL GTI / Virtual Raster Tile Index driver.</p> 
<pre>gdaltindex tile_index.gti.gpkg -ot Byte -tr 60 60 -colorinterp Red,Green,Blue --optfile my_list.txt
</pre>
<h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>C API</h2>
<p>This utility is also callable from C with <i>GDALTileIndex()</i>.</p> <h2>SEE ALSO</h2>
<p><i>Common options for raster programs</i> for other command-line options, and in particular the <i>--optfile</i> switch that can be used to specify a list of input datasets.</p> <h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

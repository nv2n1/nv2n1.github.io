---

title: "ogrtindex(1)"
name: "ogrtindex"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogrtindex/"
description: "ogrtindex – Creates a tileindex."
---

<p>ogrtindex – Creates a tileindex.</p> <h2>SYNOPSIS</h2>
<pre><code>Usage: ogrtindex [--help] [--long-usage] [--help-general]
                 [-lnum &lt;n&gt;]... [-lname &lt;name&gt;]... [-of &lt;output_format&gt;]
                 [-tileindex &lt;tileindex&gt;] [-write_absolute_path]
                 [-skip_different_projection] [-t_srs &lt;srs_def&gt;]
                 [-src_srs_name &lt;field_name&gt;]
                 [-src_srs_format {AUTO|WKT|EPSG|PROJ}]
                 [-accept_different_schemas]
                 &lt;output_dataset&gt; &lt;src_dataset&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>ogrtindex</b> program can be used to create a tileindex - a file containing a list of the identities of a bunch of other files along with their spatial extents. This is primarily intended to be used with <i>MapServer</i> for tiled access to layers using the OGR connection type.</p>
<p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal vector index</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-lnum &lt;n&gt;</b></dt> 
<dd>Add layer number <b>n</b> from each source file in the tile index.</dd>
</dl><dl> 
<dt><b>-lname &lt;name&gt;</b></dt> 
<dd>Add the layer named <b>name</b> from each source file in the tile index.</dd>
</dl><dl> 
<dt><b>-f &lt;output_format&gt;</b></dt> 
<dd>Select an output format name. The default is to create a shapefile.</dd>
</dl><dl> 
<dt><b>-tileindex &lt;field_name&gt;</b></dt> 
<dd>The name to use for the dataset name. Defaults to LOCATION.</dd>
</dl><dl> 
<dt><b>-write_absolute_path</b></dt> 
<dd>Filenames are written with absolute paths</dd>
</dl><dl> 
<dt><b>-skip_different_projection</b></dt> 
<dd>Only layers with same projection ref as layers already inserted in the tileindex will be inserted.</dd>
</dl><dl> 
<dt><b>-t_srs &lt;target_srs&gt;</b></dt> 
<dd>Extent of input files will be transformed to the desired target coordinate reference system. Using this option generates files that are not compatible with MapServer &lt; 7.2. Default creates simple rectangular polygons in the same coordinate reference system as the input vector layers.</dd>
</dl><dl> 
<dt><b>-src_srs_name &lt;field_name&gt;</b></dt> 
<dd>The name of the field to store the SRS of each tile. This field name can be used as the value of the TILESRS keyword in MapServer &gt;= 7.2.</dd>
</dl><dl> 
<dt><b>-src_srs_format {AUTO|WKT|EPSG|PROJ}</b></dt> 
<dd>The format in which the SRS of each tile must be written. Available formats are: <b>AUTO</b>, <b>WKT</b>, <b>EPSG</b>, <b>PROJ</b>.</dd>
</dl><dl> 
<dt><b>-accept_different_schemas</b></dt> 
<dd>By default ogrtindex checks that all layers inserted into the index have the same attribute schemas. If you specify this option, this test will be disabled. Be aware that resulting index may be incompatible with MapServer!</dd>
</dl><p>If no <i>-lnum</i> or <i>-lname</i> arguments are given it is assumed that all layers in source datasets should be added to the tile index as independent records.</p>
<p>If the tile index already exists it will be appended to, otherwise it will be created.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>This example would create a shapefile (<b>tindex.shp</b>) containing a tile index of the <b>BL2000_LINK</b> layers in all the NTF files in the <b>wrk</b> directory:</p> 
<pre>ogrtindex tindex.shp wrk/*.NTF
</pre>
<h2>AUTHOR</h2>
<p>Frank Warmerdam &lt;warmerdam@pobox.com&gt;, Silke Reimer &lt;silke@intevation.de&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

---
title: "pgsql2shp(1)"
name: "pgsql2shp"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pgsql2shp/"
description: "pgsql2shp – postgis to shapefile dumper"
---

<p>pgsql2shp – postgis to shapefile dumper</p>
 <h2>SYNTAX</h2>
<p>pgsql2shp [<i>options</i>] <i>database</i> [<i>schema</i><b>.</b>]<i>table</i> <br/> pgsql2shp [<i>options</i>] <i>database</i> <i>query</i></p>
 <h2>DESCRIPTION</h2>
<p>The pgsql2shp table dumper connects directly to the database and converts a table (possibly created by user query) into a shape file. It is compatible with all versions of PostGIS.</p>
<p>Version: 1.1.5 (2006/10/06)</p>
 <h2>USAGE</h2>
<p>The &lt;database&gt; is the name of the database to connect to.</p>
<p>The &lt;table&gt; is the (optionally schema-qualified) table to read spatial data from. Alternatively, you can specify a QUERY whose result will be written into the shapefile.</p>
 <h2>OPTIONS</h2>
<p>The commandline options are:</p>
<dl> 
<dt><b>-f</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Write the output to a particular filename.</dd> 
<dt><b>-h</b> &lt;<i>host</i>&gt;</dt> 
<dd>The database host to connect to.</dd> 
<dt><b>-p</b> &lt;<i>port</i>&gt;</dt> 
<dd>The port to connect to on the database host.</dd> 
<dt><b>-P</b> &lt;<i>password</i>&gt;</dt> 
<dd>The password to use when connecting to the database.</dd> 
<dt><b>-u</b> &lt;<i>user</i>&gt;</dt> 
<dd>The username to use when connecting to the database.</dd> 
<dt><b>-g</b> &lt;<i>geometry column</i>&gt;</dt> 
<dd>In the case of tables with multiple geometry columns, the geometry column to use when writing the shape file.</dd> 
<dt><b>-b</b></dt> 
<dd>Use a binary cursor. When used on pre-1.0.0 PostGIS versions this will reduce the likelihood of coordinate drift due to conversion to and from WKT format. Coordinate drifts will not occur with PostGIS 1.0.0 and newer versions. It will be slightly faster, but might fail if any NON-geometry column lacks a cast to text.</dd> 
<dt><b>-r</b></dt> 
<dd>Raw mode. Do not drop the gid field, or escape column names.</dd> 
<dt><b>-d</b></dt> 
<dd>For backward compatibility: write a 3-dimensional shape file when dumping from old (pre-1.0.0) postgis databases (the default is to write a 2-dimensional shape file in that case). Starting from postgis-1.0.0+, dimensions are fully encoded.</dd> 
<dt><b>-k</b></dt> 
<dd>Keep identifiers case (don't uppercase field names).</dd> 
<dt><b>-m</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specify a file containing a set of mappings of (long) column names to 10 character DBF column names. The content of the file is one or more lines of two names separated by white space and no trailing or leading space: <p>COLUMNNAME DBFFIELD1\n <br/> AVERYLONGCOLUMNNAME DBFFIELD2\n</p> <p>etc.</p> </dd> 
<dt><b>-?</b></dt> 
<dd>Display version and usage information.  </dd>
</dl> <h2>INSTALLATION</h2>
<p>To compile the program from source, simply run &quot;make&quot; in the source directory. Then copy the binary in your shell search path (or wherever you like). This text is also available as a man page in the ../doc/man/ directory, ready for copying it into the manual search path on unixoid systems.</p>
 <h2>EXAMPLES</h2>
<p>An example session using the dumper to create shape file from a database might look like this:</p>
<p># <b>pgsql2shp -f myfile -p 5555 my_db roads_table</b></p>
 <h2>AUTHORS</h2>
<p>Originally written by Jeff Lounsbury &lt;jeffloun@refractions.net&gt;. Improved and maintained by Sandro Santilli &lt;strk@kbt.io&gt;. Includes small contributions and improvements by others.</p>
<p>This application uses functionality from shapelib 1.2.9 by Frank Warmerdam &lt;warmerda@gdal.velocet.ca&gt; to write to ESRI Shape files.</p>
 <h2>SEE ALSO</h2>
<p>shp2pgsql(1)</p>
<p>More information is available at http://postgis.net</p>

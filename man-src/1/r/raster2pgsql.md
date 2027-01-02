---
title: "raster2pgsql(1)"
name: "raster2pgsql"
section: "1"
letter: "r"
url: "/docs/linux/man/1-raster2pgsql/"
description: "raster2pgsql – loads GDAL supported raster formats into a PostGIS raster table"
---

<p>raster2pgsql – loads GDAL supported raster formats into a PostGIS raster table</p> <h2>DESCRIPTION</h2>
<p>raster2pgsql is a raster loader executable that loads GDAL supported raster formats into sql suitable for loading into a PostGIS raster table. It is capable of loading folders of raster files as well as creating overviews of rasters.</p>
<dl> 
<dt>Since the raster2pgsql is compiled as part of PostGIS most often (unless you compile your own GDAL library), the raster types supported by the executable will be the same as those compiled in the GDAL dependency library. To get a list of raster types your particular raster2pgsql supports use the -G switch. These should be the same as those provided by your PostGIS install documented here ST_GDALDrivers if you are using the same gdal library for both.</dt> 

</dl> <h2>SYNOPTIS</h2>
<p>raster2pgsql [&lt;options&gt;] &lt;raster&gt;[ &lt;raster&gt;[ ...]] [[&lt;schema&gt;.]&lt;table&gt;]</p>
<p>Multiple rasters can also be specified using wildcards (*,?).</p> <h2>OPTIONS</h2>
<p><b>-s</b> &lt;srid&gt; Set the raster's SRID. Defaults to 0. If SRID not</p>
<dl> 
 
<dd>provided or is 0, raster's metadata will be checked to determine an appropriate SRID.</dd>
</dl>
<p><b>-b</b> &lt;band&gt; Index (1-based) of band to extract from raster. For more</p>
<dl> 
 
<dd>than one band index, separate with comma (,). Ranges can be defined by separating with dash (-). If unspecified, all bands of raster will be extracted.</dd>
</dl>
<p><b>-t</b> &lt;tile size&gt; Cut raster into tiles to be inserted one per</p>
<dl> 
 
<dd>table row. &lt;tile size&gt; is expressed as WIDTHxHEIGHT. &lt;tile size&gt; can also be &quot;auto&quot; to allow the loader to compute an appropriate tile size using the first raster and applied to all rasters.</dd>
</dl>
<p><b>-P</b> Pad right-most and bottom-most tiles to guarantee that all tiles</p>
<dl> 
 
<dd>have the same width and height.</dd>
</dl>
<dl> 
<dt><b>-R</b></dt> 
<dd>Register the raster as an out-of-db (filesystem) raster. Provided raster should have absolute path to the file</dd>
<dd>(<b>-d</b>|a|c|p) These are mutually exclusive options:</dd></dl>
<dl> 
<dt><b>-d</b></dt> 
<dd>Drops the table, then recreates it and populates it with current raster data.</dd> 
<dt><b>-a</b></dt> 
<dd>Appends raster into current table, must be exactly the same table schema.</dd> 
<dt><b>-c</b></dt> 
<dd>Creates a new table and populates it, this is the default if you do not specify any options.</dd> 
<dt><b>-p</b></dt> 
<dd>Prepare mode, only creates the table.</dd>
</dl>
<p><b>-f</b> &lt;column&gt; Specify the name of the raster column</p>
<dl> 
<dt><b>-F</b></dt> 
<dd>Add a column with the filename of the raster.</dd>
</dl>
<p><b>-n</b> &lt;column&gt; Specify the name of the filename column. Implies <b>-F</b>.</p>
<p><b>-l</b> &lt;overview factor&gt; Create overview of the raster. For more than</p>
<dl> 
 
<dd>one factor, separate with comma(,). Overview table name follows the pattern o_&lt;overview factor&gt;_&lt;table&gt;. Created overview is stored in the database and is not affected by <b>-R</b>.</dd>
</dl>
<dl> 
<dt><b>-q</b></dt> 
<dd>Wrap PostgreSQL identifiers in quotes.</dd> 
<dt><b>-I</b></dt> 
<dd>Create a GIST spatial index on the raster column. The ANALYZE command will automatically be issued for the created index.</dd> 
<dt><b>-M</b></dt> 
<dd>Run VACUUM ANALYZE on the table of the raster column. Most useful when appending raster to existing table with <b>-a</b>.</dd> 
<dt><b>-C</b></dt> 
<dd>Set the standard set of constraints on the raster column after the rasters are loaded. Some constraints may fail if one or more rasters violate the constraint.</dd> 
<dt><b>-x</b></dt> 
<dd>Disable setting the max extent constraint. Only applied if <b>-C</b> flag is also used.</dd> 
<dt><b>-r</b></dt> 
<dd>Set the constraints (spatially unique and coverage tile) for regular blocking. Only applied if <b>-C</b> flag is also used.</dd>
</dl>
<p><b>-T</b> &lt;tablespace&gt; Specify the tablespace for the new table.</p>
<dl> 
 
<dd>Note that indices (including the primary key) will still use the default tablespace unless the <b>-X</b> flag is also used.</dd>
</dl>
<p><b>-X</b> &lt;tablespace&gt; Specify the tablespace for the table's new index.</p>
<dl> 
 
<dd>This applies to the primary key and the spatial index if the <b>-I</b> flag is used.</dd>
</dl>
<p><b>-N</b> &lt;nodata&gt; NODATA value to use on bands without a NODATA value.</p>
<dl> 
<dt><b>-k</b></dt> 
<dd>Skip NODATA value checks for each raster band.</dd>
</dl>
<p><b>-E</b> &lt;endian&gt; Control endianness of generated binary output of</p>
<dl> 
 
<dd>raster. Use 0 for XDR and 1 for NDR (default). Only NDR is supported at this time.</dd>
</dl>
<p><b>-V</b> &lt;version&gt; Specify version of output WKB format. Default</p>
<dl> 
 
<dd>is 0. Only 0 is supported at this time.</dd>
</dl>
<dl> 
<dt><b>-e</b></dt> 
<dd>Execute each statement individually, do not use a transaction.</dd> 
<dt><b>-Y</b></dt> 
<dd>Use COPY statements instead of INSERT statements.</dd> 
<dt><b>-G</b></dt> 
<dd>Print the supported GDAL raster formats.</dd> 
<dt>-?</dt> 
<dd>Display the help screen.</dd>
</dl>

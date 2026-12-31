---

title: "ogrlineref(1)"
name: "ogrlineref"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ogrlineref/"
description: "ogrlineref – Create linear reference and provide some calculations using it."
---

<p>ogrlineref – Create linear reference and provide some calculations using it.</p> <h2>SYNOPSIS</h2>
<pre><code>ogrlineref [--help] [--help-general] [-progress] [-quiet]
           [-f &lt;format_name&gt;] [-dsco &lt;NAME&gt;=&lt;VALUE&gt;]... [-lco &lt;NAME&gt;=&lt;VALUE&gt;]...
           [-create]
           [-l &lt;src_line_datasource_name&gt;] [-ln &lt;layer_name&gt;] [-lf &lt;field_name&gt;]
           [-p &lt;src_repers_datasource_name&gt;] [-pn &lt;layer_name&gt;] [-pm &lt;pos_field_name&gt;] [-pf &lt;field_name&gt;]
           [-r &lt;src_parts_datasource_name&gt;] [-rn &lt;layer_name&gt;]
           [-o &lt;dst_datasource_name&gt;] [-on &lt;layer_name&gt;] [-of &lt;field_name&gt;] [-s &lt;step&gt;]
           [-get_pos] [-x &lt;long&gt;] [-y &lt;lat&gt;]
           [-get_coord] [-m &lt;position&gt;]
           [-get_subline] [-mb &lt;position&gt;] [-me &lt;position&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ogrlineref</b> program can be used to:</p> <ul> <li>create a linear reference file from input data</li> <li>return the &quot;linear referenced&quot; distance for the projection of the input coordinates (point) on the path</li> <li>return the coordinates (point) on the path according to the &quot;linear referenced&quot; distance</li> <li>return the portion of the path according to the &quot;linear referenced&quot; begin and end distances</li>
</ul><p>The <b>ogrlineref</b> utility creates a linear reference - a file containing segments of a certain length (e.g. 1 km in reference units.) The user can get coordinates, linear referenced distances or sublines (subpaths) from this file. The utility does not require the <b>M</b> or <b>Z</b> components in the geometry. The results can be stored in any OGR supported format. Also some information is written to the stdout.</p> <dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-progress</b></dt> 
<dd>Show progress.</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress progress messages and other non-error output.</dd>
</dl><dl> 
<dt><b>-f &lt;format_name&gt;</b></dt> 
<dd>Select an output format name. The default is to create a shapefile.</dd>
</dl><dl> 
<dt><b>-dsco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Dataset creation option (format specific)</dd>
</dl><dl> 
<dt><b>-lco &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Layer creation option (format specific).</dd>
</dl><dl> 
<dt><b>-create</b></dt> 
<dd>Create the linear reference file (linestring of parts).</dd>
</dl><dl> 
<dt><b>-l &lt;src_line_datasource_name&gt;</b></dt> 
<dd>The path to input linestring datasource (e.g. the road)</dd>
</dl><dl> 
<dt><b>-ln &lt;layer_name&gt;</b></dt> 
<dd>The layer name in datasource</dd>
</dl><dl> 
<dt><b>-lf &lt;field_name&gt;</b></dt> 
<dd>The field name of unique values to separate the input lines (e.g. the set of roads).</dd>
</dl><dl> 
<dt><b>-p &lt;src_repers_datasource_name&gt;</b></dt> 
<dd>The path to linear references points (e.g. the road mile-stones)</dd>
</dl><dl> 
<dt><b>-pn &lt;layer_name&gt;</b></dt> 
<dd>The layer name in datasource</dd>
</dl><dl> 
<dt><b>-pm &lt;pos_field_name&gt;</b></dt> 
<dd>The field name of distances along path (e.g. mile-stones values)</dd>
</dl><dl> 
<dt><b>-pf &lt;field_name&gt;</b></dt> 
<dd>The field name of unique values to map input reference points to lines.</dd>
</dl><dl> 
<dt><b>-r &lt;src_parts_datasource_name&gt;</b></dt> 
<dd>The path to linear reference file.</dd>
</dl><dl> 
<dt><b>-rn &lt;layer_name&gt;</b></dt> 
<dd>The layer name in datasource</dd>
</dl><dl> 
<dt><b>-o &lt;dst_datasource_name&gt;</b></dt> 
<dd>The path to output linear reference file (linestring datasource)</dd>
</dl><dl> 
<dt><b>-on &lt;layer_name&gt;</b></dt> 
<dd>The layer name in datasource</dd>
</dl><dl> 
<dt><b>-of &lt;field_name&gt;</b></dt> 
<dd>The field name for storing the unique values of input lines</dd>
</dl><dl> 
<dt><b>-s &lt;step&gt;</b></dt> 
<dd>The part size in linear units</dd>
</dl><dl> 
<dt><b>-get_pos</b></dt> 
<dd>Return linear referenced position for input X, Y</dd>
</dl><dl> 
<dt><b>-x &lt;long&gt;</b></dt> 
<dd>Input X coordinate</dd>
</dl><dl> 
<dt><b>-y &lt;lat&gt;</b></dt> 
<dd>Input Y coordinate</dd>
</dl><dl> 
<dt><b>-get_coord</b></dt> 
<dd>Return point on path for input linear distance</dd>
</dl><dl> 
<dt><b>-m &lt;position&gt;</b></dt> 
<dd>The input linear distance</dd>
</dl><dl> 
<dt><b>-get_subline</b></dt> 
<dd>Return the portion of the input path from and to input linear positions.</dd>
</dl><dl> 
<dt><b>-mb &lt;position&gt;</b></dt> 
<dd>The input begin linear distance</dd>
</dl><dl> 
<dt><b>-me &lt;position&gt;</b></dt> 
<dd>The input end linear distance</dd>
</dl><h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>This example would create a shapefile (<b>parts.shp</b>) containing a data needed for linear referencing (1 km parts):</p> 
<pre>ogrlineref -create -l roads.shp -p references.shp -pm dist -o parts.shp -s 1000 -progress
</pre>
<h2>AUTHOR</h2>
<p>Dmitry Baryshnikov &lt;polimax@mail.ru&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>

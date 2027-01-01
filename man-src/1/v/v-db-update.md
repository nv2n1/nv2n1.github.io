---
title: "v.db.update(1)"
name: "v-db-update"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-db-update/"
description: "v.db.update – Updates a column in the attribute table connected to a vector map."
---

<p><i></i><b>v.db.update</b> - Updates a column in the attribute table connected to a vector map.</p> <h2>KEYWORDS</h2>
<p>vector, attribute table, database, attribute update, type casting</p> <h2>SYNOPSIS</h2>
<p>v.db.update v.db.update --help v.db.update map=name layer=string column=name [value=string] [query_column=name] [where=sql_query] [sqliteextra=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of attribute column to update</dd> 
<dt><b>value</b>=<i>string</i></dt> 
<dd>Literal value to update the column with</dd> 
<dt><b>query_column</b>=<i>name</i></dt> 
<dd>Name of other attribute column to query, can be combination of columns (e.g. co1+col2)</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>sqliteextra</b>=<i>name</i></dt> 
<dd>Name of SQLite extension file for extra functions (SQLite backend only)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.db.update</i> assigns a new value to a column in the attribute table connected to a given map. The <i>value</i> parameter allows updating with a literal value. Alternatively, with the <i>qcol</i> parameter values can be copied from another column in the table or be the result of a combination or transformation of other columns.</p> <h2>NOTES</h2>
<p><i>v.db.update</i> is just a front-end to <i>db.execute</i> to allow easier usage.</p>
<p>For complex SQL UPDATE statements, <i>db.execute</i> should be used.</p> <h2>EXAMPLES</h2> <h3>Replacing of NULL values</h3>
<p>In this example, selectively display lakes without (blue) and with NULL (red) are shown to find out which type is undefined. In the original map there are lakes missing FTYPE attribute which are wetlands along streams. These NULL attributes are replaced with the landuse type WETLAND: <br/>
</p>
<pre>g.copy vect=lakes,mylakes
v.db.select mylakes
v.db.select mylakes where=&quot;FTYPE IS NULL&quot;
# display the lakes, show undefined FTYPE lakes in red
g.region vector=mylakes
d.mon wx0
d.vect mylakes where=&quot;FTYPE NOT NULL&quot; type=area col=blue
d.vect mylakes where=&quot;FTYPE IS NULL&quot; type=area col=red
# replace NULL with FTYPE WETLAND
v.db.update mylakes col=FTYPE value=WETLAND \
            where=&quot;FTYPE IS NULL&quot;
v.db.select mylakes
</pre> <h3>Updating of columns with on the fly calculation</h3>
<p>Spearfish example: adding new column, copying values from another table column with on the fly calculation: <br/>
</p>
<pre>g.copy vect=fields,myfields
v.db.addcolumn myfields col=&quot;polynum integer&quot;
v.db.update myfields col=polynum qcol=&quot;cat*2&quot;
v.db.select myfields
</pre> <h3>Type casting</h3>
<p>Type cast (type conversion) of strings to double precision (unsupported by DBF driver): <br/>
</p>
<pre>g.copy vect=geodetic_pts,mygeodetic_pts
v.db.update mygeodetic_pts col=zval qcol=&quot;CAST(z_value AS double precision)&quot; \
            where=&quot;z_value &lt;&gt; ’N/A’&quot;
</pre> <h3>Updating of columns with on the fly calculation (SQLite extended functions)</h3>
<p>Note: this requires SQLite extended functions. For details see the GRASS Wiki (compilation of libsqlitefunctions.so and libsqlitefunctions.dll).</p>
<p>North Carolina data set example: adding new column, copying values from another table column with on the fly calculation: <br/>
</p>
<pre>g.copy vect=precip_30ynormals,myprecip_30ynormals
v.db.addcolumn myprecip_30ynormals column=&quot;logjuly double precision&quot;
v.db.update myprecip_30ynormals column=&quot;logjuly&quot; query_column=&quot;log(jul)&quot; \
  sqliteextra=$HOME/sqlite_extensions/libsqlitefunctions.so
v.db.select myprecip_30ynormals columns=jul,logjuly
jul|logjuly
132.842|4.88916045210132
127|4.84418708645859
124.206|4.82194147751127
104.648|4.65060233738593
98.298|4.58800368106618
...
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>db.execute,</i> <i>v.db.addcolumn,</i> <i>v.db.addtable,</i> <i>v.db.connect,</i> <i>v.db.droptable,</i> <i>v.db.join,</i> <i>v.db.select</i> <i></i></p>
<p><i></i> <i>GRASS SQL interface</i> <i></i></p> <h2>AUTHOR</h2>
<p>Moritz Lennert (mlennert@club.worldonline.be)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.db.update source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

---
title: "v.dissolve(1)"
name: "v-dissolve"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-dissolve/"
description: "v.dissolve – Dissolves adjacent or overlapping features sharing a common category number or attribute."
---

<p><i></i><b>v.dissolve</b> - Dissolves adjacent or overlapping features sharing a common category number or attribute.</p> <h2>KEYWORDS</h2>
<p>vector, dissolve, area, line</p> <h2>SYNOPSIS</h2>
<p>v.dissolve v.dissolve --help v.dissolve input=name [layer=string] [column=name] output=name [aggregate_columns=name[,name,...]] [aggregate_methods=string[,string,...]] [result_columns=name[,name,...]] [aggregate_backend=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name. <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>column</b>=<i>name</i></dt> 
<dd>Name of attribute column used to dissolve features</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>aggregate_columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Names of attribute columns to get aggregate statistics for <br/> One column name or SQL expression per method if result columns are specified</dd> 
<dt><b>aggregate_methods</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Aggregate statistics method (e.g., sum) <br/> Default is all available basic statistics for a given backend (for sql backend: avg, count, max, min, sum)</dd> 
<dt><b>result_columns</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>New attribute column names for aggregate statistics results <br/> Defaults to aggregate column name and statistics name and can contain type</dd> 
<dt><b>aggregate_backend</b>=<i>string</i></dt> 
<dd>Backend for attribute aggregation <br/> Default is sql unless the provided aggregate methods are for univar <br/> Options: <i>sql, univar</i> <br/> <b>sql</b>: Uses SQL attribute database <br/> <b>univar</b>: Uses v.db.univar</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>v.dissolve</i> module is used to merge adjacent or overlapping features in a vector map that share the same category value. The resulting merged feature(s) retain this category value.</p>
<p><i></i> <i>Figure: Areas with the same attribute value (first image) are merged</i> <i>into one (second image).</i> <i></i></p>
<p>Instead of dissolving features based on the category values, the user can define an integer or string column using the <b>column</b> parameter. In that case, features that share the same value in that column are dissolved. Note, the newly created layer does not retain the category (cat) values from the input layer.</p>
<p>Note that multiple areas with the same category or the same attribute value that are not adjacent are merged into one entity, which consists of multiple features, i.e., a multipart feature.</p> <h3>Attribute aggregation</h3>
<p>The attributes of merged areas can be aggregated using various aggregation methods. The specific methods available depend on the backend used for aggregation. Two aggregate backends (specified with the <b>aggregate_backend</b> parameter) are available, <i>univar</i> and <i>sql</i>. The backend is determined automatically based on the requested methods. When the function is one of the <i>SQL</i> build-in aggregate functions, the <i>sql</i> backend is used. Otherwise, the <i>univar</i> backend is used.</p>
<p>The default behavior is intended for interactive use and testing. For scripting and other automated usage, explicitly specifying the backend with the <b>aggregate_backend</b> parameter is strongly recommended. When choosing, note that the <i>sql</i> aggregate backend, regardless of the underlying database, will typically perform significantly better than the <i>univar</i> backend.</p> <h3>Aggregation using univar backend</h3>
<p>When <i>univar</i> is used, the methods available are the ones which <i>v.db.univar</i> uses by default, i.e., <i>n</i>, <i>min</i>, <i>max</i>, <i>range</i>, <i>mean</i>, <i>mean_abs</i>, <i>variance</i>, <i>stddev</i>, <i>coef_var</i>, and <i>sum</i>.</p> <h3>Aggregation using sql backend</h3>
<p>When the <i>sql</i> backend is used, the methods depend on the SQL database backend used for the attribute table of the input vector. For SQLite, there are at least the following built-in aggregate functions: <i>count</i>, <i>min</i>, <i>max</i>, <i>avg</i>, <i>sum</i>, and <i>total</i>. For PostgreSQL, the list of aggregate functions is much longer and includes, e.g., <i>count</i>, <i>min</i>, <i>max</i>, <i>avg</i>, <i>sum</i>, <i>stddev</i>, and <i>variance</i>.</p> <h3>Defining the aggregation method</h3>
<p>If only the parameter <b>aggregate_columns</b> is provided, all the following aggregation statistics are calculated: <i>n</i>, <i>min</i>, <i>max</i>, <i>mean</i>, and <i>sum</i>. If the <i>univar</i> backend is specified, all the available methods for the <i>univar</i> backend are used.</p>
<p>The <b>aggregate_methods</b> parameter can be used to specify which aggregation statistics should be computed. Alternatively, the parameter <b>aggregate_columns</b> can be used to specify the method using SQL syntax. This provides the highest flexibility, and it is suitable for scripting. The SQL statement should specify both the column and the functions applied, e.g., <br/>
</p>
<pre>aggregate_columns=&quot;sum(cows) / sum(animals)&quot;.
</pre>
<p>Note that when the <b>aggregate_columns</b> parameter is used, the <i>sql</i> backend should be used. In addition, the <b>aggregate_columns</b> and <b>aggregate_methods</b> cannot be used together.</p>
<p>For convenience, certain methods, namely <i>n</i>, <i>count</i>, <i>mean</i>, and <i>avg</i>, are automatically converted to the appropriate name for the selected backend. However, for scripting, it is recommended to specify the appropriate method (function) name for the backend, as the conversion is a heuristic that may change in the future.</p>
<p>If the <b>result_columns</b> is not provided, each method is applied to each column specified by <b>aggregate_columns</b>. This results in a column for each of the combinations. These result columns have auto-generated names based on the aggregate column and method. For example, setting the following parameters: <br/>
</p>
<pre>aggregate_columns=A,B
aggregate_methods=sum,n
</pre>
<p>results in the following columns: A_sum, A_n, B_sum, B_n. See the Examples section.</p>
<p>If the <b>result_column</b> is provided, each method is applied only once to the matching column in the aggregate column list, and the result will be available under the name of the matching result column. For example, setting the following parameter: <br/>
</p>
<pre>aggregate_columns=A,B
aggregate_methods=sum,max
result_column=sum_a, n_b
</pre>
<p>results in the column <i>sum_a</i> with the sum of the values of <i>A</i> and the column <i>n_b</i> with the max of <i>B</i>. Note that the number of items in <b>aggregate_columns</b>, <b>aggregate_methods</b> (unless omitted), and <b>result_column</b> needs to match, and no combinations are created on the fly. See the Examples section.</p>
<p>For scripting, it is recommended to specify all resulting column names, while for interactive use, automatically created combinations are expected to be beneficial, especially for exploratory analysis.</p>
<p>The type of the result column is determined based on the method selected. For <i>n</i> and <i>count</i>, the type is INTEGER and for all other methods, it is DOUBLE. Aggregate methods that produce other types require the type to be specified as part of the <b>result_columns</b>. A type can be provided in <b>result_columns</b> using the SQL syntax name type, e.g., sum_of_values double precision. Type specification is mandatory when SQL syntax is used in <b>aggregate_columns</b> (and <b>aggregate_methods</b> is omitted).</p> <h2>NOTES</h2>
<p>GRASS defines a vector area as a composite entity consisting of a set of closed boundaries and a centroid. The centroids must contain a category number (see <i>v.centroids</i>), this number is linked to area attributes and database links.</p>
<p>Multiple attributes may be linked to a single vector entity through numbered fields referred to as layers. Refer to <i>v.category</i> for more details.</p>
<p>Merging of areas can also be accomplished using v.extract -d which provides some additional options. In fact, <i>v.dissolve</i> is simply a front-end to that module. The use of the <i>column</i> parameter adds a call to <i>v.reclass</i> before.</p> <h2>EXAMPLES</h2> <h3>Basic use</h3>
<pre>v.dissolve input=undissolved output=dissolved
</pre> <h3>Dissolving based on column attributes</h3>
<p>North Carolina data set: <br/>
</p>
<pre>g.copy vect=soils_general,mysoils_general
v.dissolve mysoils_general output=mysoils_general_families column=GSL_NAME
</pre> <h3>Dissolving adjacent SHAPE files to remove tile boundaries</h3>
<p>If tile boundaries of adjacent maps (e.g. CORINE Landcover SHAPE files) have to be removed, an extra step is required to remove duplicated boundaries: <br/>
</p>
<pre># patch tiles after import:
v.patch -e `g.list type=vector pat=&quot;clc2000_*&quot; separator=&quot;,&quot;` out=clc2000_patched
# remove duplicated tile boundaries:
v.clean clc2000_patched out=clc2000_clean tool=snap,break,rmdupl thresh=.01
# dissolve based on column attributes:
v.dissolve input=clc2000_clean output=clc2000_final col=CODE_00
</pre> <h3>Attribute aggregation</h3>
<p>While dissolving, we can aggregate attribute values of the original features. Let’s aggregate area in acres (ACRES) of all municipal boundaries (boundary_municp) in the full NC dataset while dissolving common boundaries based on the name in the DOTURBAN_N column (long lines are split with backslash marking continued line as in Bash): <br/>
</p>
<pre>v.dissolve input=boundary_municp column=DOTURBAN_N output=municipalities \
    aggregate_columns=ACRES
</pre>
<p>To inspect the result, we will use <i>v.db.select</i> retrieving only one row for DOTURBAN_N == ’Wadesboro’: <br/>
</p>
<pre>v.db.select municipalities where=&quot;DOTURBAN_N == ’Wadesboro’&quot; separator=tab
</pre>
<p>The resulting table may look like this: <br/>
</p>
<pre>cat  DOTURBAN_N    ACRES_n    ACRES_min    ACRES_max    ACRES_mean    ACRES_sum
66   Wadesboro     2          634.987      3935.325     2285.156      4570.312
</pre>
<p>The above created multiple columns for each of the statistics computed by default. We can limit the number of statistics computed by specifying the method which should be used: <br/>
</p>
<pre>v.dissolve input=boundary_municp column=DOTURBAN_N output=municipalities_2 \
    aggregate_columns=ACRES aggregate_methods=sum
</pre>
<p>The above gives a single column with the sum for all values in the ACRES column for each group of original features which had the same value in the DOTURBAN_N column and are now dissolved (merged) into one.</p> <h3>Aggregating multiple attributes</h3>
<p>Expanding on the previous example, we can compute values for multiple columns at once by adding more columns to the <b>aggregate_columns</b> option. We will compute average of values in the NEW_PERC_G column: <br/>
</p>
<pre>v.dissolve input=boundary_municp column=DOTURBAN_N output=municipalities_3 \
    aggregate_columns=ACRES,NEW_PERC_G aggregate_methods=sum,avg
</pre>
<p>By default, all methods specified in the <b>aggregate_methods</b> are applied to all columns, so result of the above is four columns. While this is convenient for getting multiple statistics for similar columns (e.g. averages and standard deviations of multiple population statistics columns), in our case, each column is different and each aggregate method should be applied only to its corresponding column.</p>
<p>The <i>v.dissolve</i> module will apply each aggregate method only to the corresponding column when column names for the results are specified manually with the <b>result_columns</b> option: <br/>
</p>
<pre>v.dissolve input=boundary_municp column=DOTURBAN_N output=municipalities_4 \
    aggregate_columns=ACRES,NEW_PERC_G aggregate_methods=sum,avg \
    result_columns=acres,new_perc_g
</pre>
<p>Now we have full control over what columns are created, but we also need to specify an aggregate method for each column even when the aggregate methods are the same: <br/>
</p>
<pre>v.dissolve input=boundary_municp column=DOTURBAN_N output=municipalities_5 \
    aggregate_columns=ACRES,DOTURBAN_N,TEXT_NAME aggregate_methods=sum,count,count \
    result_columns=acres,number_of_parts,named_parts
</pre>
<p>While it is often not necessary to specify aggregate methods or names for interactive exploratory analysis, specifying both <b>aggregate_methods</b> and <b>result_columns</b> manually is a best practice for scripting (unless SQL syntax is used for <b>aggregate_columns</b>, see below).</p> <h3>Aggregating using SQL syntax</h3>
<p>The aggregation can be done also using the full SQL syntax and set of aggregate functions available for a given attribute database backend. Here, we will assume the default SQLite database backend for attribute.</p>
<p>Modifying the previous example, we will now specify the SQL aggregate function calls explicitly instead of letting <i>v.dissolve</i> generate them for us. We will compute sum of the ACRES column using sum(ACRES) (alternatively, we could use SQLite specific total(ACRES) which returns zero even when all values are NULL). Further, we will count number of aggregated (i.e., dissolved) parts using count(*) which counts all rows regardless of NULL values. Then, we will count all unique names of parts as distinguished by the MB_NAME column using count(distinct MB_NAME). Finally, we will collect all these names into a comma-separated list using group_concat(MB_NAME): <br/>
</p>
<pre>v.dissolve input=boundary_municp column=DOTURBAN_N output=municipalities_6 \
    aggregate_columns=&quot;total(ACRES),count(*),count(distinct MB_NAME),group_concat(MB_NAME)&quot; \
    result_columns=&quot;acres REAL,named_parts INTEGER,unique_names INTEGER,names TEXT&quot;
</pre>
<p>Here, <i>v.dissolve</i> doesn’t make any assumptions about the resulting column types, so we specified both named and the type of each column.</p>
<p>When working with general SQL syntax, <i>v.dissolve</i> turns off its checks for number of aggregate and result columns to allow for all SQL syntax to be used for aggregate columns. This allows us to use also functions with multiple parameters, for example specify separator to be used with <i>group_concat</i>: <br/>
</p>
<pre>v.dissolve input=boundary_municp column=DOTURBAN_N output=municipalities_7 \
    aggregate_columns=&quot;group_concat(MB_NAME, ’;’)&quot; \
    result_columns=&quot;names TEXT&quot;
</pre>
<p>To inspect the result, we will use <i>v.db.select</i> retrieving only one row for DOTURBAN_N == ’Wadesboro’: <br/>
</p>
<pre>v.db.select municipalities_7 where=&quot;DOTURBAN_N == ’Wadesboro’&quot; separator=tab
</pre>
<p>The resulting table may look like this: <br/>
</p>
<pre>cat	DOTURBAN_N	names
66	Wadesboro	Wadesboro;Lilesville
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.category,</i> <i>v.centroids,</i> <i>v.extract,</i> <i>v.reclass,</i> <i>v.db.univar,</i> <i>v.db.select</i> <i></i></p> <h2>AUTHORS</h2>
<p>M. Hamish Bowman, Department of Marine Science, Otago University, New Zealand (module) <br/> Markus Neteler (column support) <br/> Trevor Wiens (help page) <br/> Vaclav Petras, NC State University, Center for Geospatial Analytics, GeoForAll Lab (aggregate statistics)</p> <h2>SOURCE CODE</h2>
<p>Available at: v.dissolve source code (history)</p>
<p>Latest change: Saturday Oct 11 04:38:40 2025 in commit: 3dd71f5fab83b72a2db2da959fe075c5b3b52200</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

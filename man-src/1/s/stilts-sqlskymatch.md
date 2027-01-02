---
title: "stilts-sqlskymatch(1)"
name: "stilts-sqlskymatch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-sqlskymatch/"
description: "stilts-sqlskymatch – Crossmatches table on sky position against SQL table"
---

<p>stilts-sqlskymatch – Crossmatches table on sky position against SQL table</p> <h2>SYNOPSIS</h2>
<pre><code>stilts sqlskymatch [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [ra=&lt;expr&gt;] [dec=&lt;expr&gt;] [sr=&lt;expr/deg&gt;] [find=best|all|each] [usefoot=true|false] [footnside=&lt;int-value&gt;] [copycols=&lt;colid-list&gt;] [scorecol=&lt;col-name&gt;] [erract=abort|ignore|retry|retry&lt;n&gt;] [ostream=true|false] [fixcols=none|dups|all] [suffix0=&lt;label&gt;] [suffix1=&lt;label&gt;] [db=&lt;jdbc-url&gt;] [user=&lt;value&gt;] [password=&lt;value&gt;] [dbtable=&lt;table-name&gt;] [dbra=&lt;sql-col&gt;] [dbdec=&lt;sql-col&gt;] [dbunit=deg|rad] [tiling=hpx&lt;K&gt;|healpixnest&lt;K&gt;|healpixring&lt;K&gt;|htm&lt;K&gt;] [dbtile=&lt;sql-col&gt;] [selectcols=&lt;sql-cols&gt;] [where=&lt;sql-condition&gt;] [preparesql=true|false]</code></pre><h2>DESCRIPTION</h2>
<p><i>sqlskymatch</i> resembles <i>coneskymatch</i>, but instead of sending an HTTP query to a remote cone search service for each match (i.e. each row of the input table), it executes an SQL query directly. The query is a SELECT statement with a WHERE clause which makes restrictions on Right Ascension and Declination columns; the names of these columns must be given as parameters. The effect is that of a spatial join between a client-side table and a table stored in the database.</p>

<p>This command can only be used if you have access to an SQL database via JDBC. The details of how to configure a JDBC connection to a database are discussed in SUN/256 - obviously you will need a database to connect to and appropriate read permissions on it as well as the relevant drivers.</p>

<p>Note: this task was known as <i>sqlcone</i> in its experimental form in STILTS v1.3.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>ifmt=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the input table as specified by parameter <i>in</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>istream=</b><i>true|false</i></dt> 

</dl>
<p>If set true, the input table specified by the <i>in</i> parameter will be read as a stream. It is necessary to give the <i>ifmt</i> parameter in this case. Depending on the required operations and processing mode, this may cause the read to fail (sometimes it is necessary to read the table more than once). It is not normally necessary to set this flag; in most cases the data will be streamed automatically if that is the best thing to do. However it can sometimes result in less resource usage when processing large files in certain formats (such as VOTable). This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>in=</b><i>&lt;table&gt;</i></dt> 

</dl>
<p>The location of the input table. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmt</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>icmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the input table as specified by parameter <i>in</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>ocmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the output table, after all other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>omode=</b><i>out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui</i></dt> 

</dl>
<p>The mode in which the result table will be output. The default mode is <i>out</i>, which means that the result will be written as a new table to disk or elsewhere, as determined by the <i>out</i> and <i>ofmt</i> parameters. However, there are other possibilities, which correspond to uses to which a table can be put other than outputting it, such as displaying metadata, calculating statistics, or populating a table in an SQL database. For some values of this parameter, additional parameters (<i>&lt;mode-args&gt;</i>) are required to determine the exact behaviour.</p><p>Possible values are</p> 
<ul> <li><i>out</i></li> <li><i>meta</i></li> <li><i>stats</i></li> <li><i>count</i></li> <li><i>checksum</i></li> <li><i>cgi</i></li> <li><i>discard</i></li> <li><i>topcat</i></li> <li><i>samp</i></li> <li><i>tosql</i></li> <li><i>gui</i></li>
</ul>
<p><br/> Use the <i>help=omode</i> flag or see SUN/256 for more information.</p> <dl> 
<dt><b>out=</b><i>&lt;out-table&gt;</i></dt> 

</dl>
<p>The location of the output table. This is usually a filename to write to. If it is equal to the special value &quot;-&quot; (the default) the output table will be written to standard output.</p><p>This parameter must only be given if <i>omode</i> has its default value of &quot;<i>out</i>&quot;.</p>
 <dl> 
<dt><b>ofmt=</b><i>&lt;out-format&gt;</i></dt> 

</dl>
<p>Specifies the format in which the output table will be written (one of the ones in SUN/256 - matching is case-insensitive and you can use just the first few letters). If it has the special value &quot;<i>(auto)</i>&quot; (the default), then the output filename will be examined to try to guess what sort of file is required usually by looking at the extension. If it's not obvious from the filename what output format is intended, an error will result.</p><p>This parameter must only be given if <i>omode</i> has its default value of &quot;<i>out</i>&quot;.</p>
 <dl> 
<dt><b>ra=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Right ascension in degrees in the coordinate system for the position of each row of the input table. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
<dt><b>dec=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Declination in degrees in the coordinate system for the position of each row of the input table. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
<dt><b>sr=</b><i>&lt;expr/deg&gt;</i></dt> 

</dl>
<p>Expression which evaluates to the search radius in degrees for the request at each row of the input table. This will often be a constant numerical value, but may be the name or ID of a column in the input table, or a function involving one.</p> <dl> 
<dt><b>find=</b><i>best|all|each</i></dt> 

</dl>
<p>Determines which matches are retained.</p>

<ul> <li><i>best</i>: Only the matching query table row closest to the input table row will be output. Input table rows with no matches will be omitted. (Note this corresponds to the <i>best1</i> option in the pair matching commands, and <i>best1</i> is a permitted alias).</li> <li><i>all</i>: All query table rows which match the input table row will be output. Input table rows with no matches will be omitted.</li> <li><i>each</i>: There will be one output table row for each input table row. If matches are found, the closest one from the query table will be output, and in the case of no matches, the query table columns will be blank.</li>
</ul> 
 <dl> 
<dt><b>usefoot=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether an attempt will be made to restrict searches in accordance with available footprint information. If this is set true, then before any of the per-row queries are performed, an attempt may be made to acquire footprint information about the servce. If such information can be obtained, then queries which fall outside the footprint, and hence which are known to yield no results, are skipped. This can speed up the search considerably.</p><p>Currently, the only footprints available are those provided by the CDS MOC (Multi-Order Coverage map) service, which covers VizieR and a few other cone search services.</p>
 <dl> 
<dt><b>footnside=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Determines the HEALPix Nside parameter for use with the MOC footprint service. This tuning parameter determines the resolution of the footprint if available. Larger values give better resolution, hence a better chance of avoiding unnecessary queries, but processing them takes longer and retrieving and storing them is more expensive.</p><p>The value must be a power of 2, and at the time of writing, the MOC service will not supply footprints at resolutions greater than nside=512, so it should be &lt;=512.</p>
<p>Only used if <i>usefoot=true</i>.</p>
 <dl> 
<dt><b>copycols=</b><i>&lt;colid-list&gt;</i></dt> 

</dl>
<p>List of columns from the input table which are to be copied to the output table. Each column identified here will be prepended to the columns of the combined output table, and its value for each row taken from the input table row which provided the parameters of the query which produced it. See SUN/256 for list syntax. The default setting is &quot;<i>*</i>&quot;, which means that all columns from the input table are included in the output.</p> <dl> 
<dt><b>scorecol=</b><i>&lt;col-name&gt;</i></dt> 

</dl>
<p>Gives the name of a column in the output table to contain the distance between the requested central position and the actual position of the returned row. The distance returned is an angular distance in degrees. If a null value is chosen, no distance column will appear in the output table.</p> <dl> 
<dt><b>erract=</b><i>abort|ignore|retry|retry&lt;n&gt;</i></dt> 

</dl>
<p>Determines what will happen if any of the individual cone search requests fails. By default the task aborts. That may be the best thing to do, but for unreliable or poorly implemented services you may find that some searches fail and others succeed so it can be best to continue operation in the face of a few failures. The options are:</p>

<ul> <li><i>abort</i>: Failure of any query terminates the task.</li> <li><i>ignore</i>: Failure of a query is treated the same as a query which returns no rows.</li> <li><i>retry</i>: Failed queries are retried until they succeed; an increasing delay is introduced for each failure. Use with care - if the failure is for some good, or at least reproducible reason this could prevent the task from ever completing.</li> <li><i>retry&lt;n&gt;</i>: Failed queries are retried at most a fixed number <i>&lt;n&gt;</i> of times; an increasing delay is introduced for each failure. If failures persist the task terminates.</li>
</ul> 
 <dl> 
<dt><b>ostream=</b><i>true|false</i></dt> 

</dl>
<p>If set true, this will cause the operation to stream on output, so that the output table is built up as the results are obtained from the cone search service. The disadvantage of this is that some output modes and formats need multiple passes through the data to work, so depending on the output destination, the operation may fail if this is set. Use with care (or be prepared for the operation to fail).</p> <dl> 
<dt><b>fixcols=</b><i>none|dups|all</i></dt> 

</dl>
<p>Determines how input columns are renamed before use in the output table. The choices are:</p>

<ul> <li><i>none</i>: columns are not renamed</li> <li><i>dups</i>: columns which would otherwise have duplicate names in the output will be renamed to indicate which table they came from</li> <li><i>all</i>: all columns will be renamed to indicate which table they came from</li>
</ul>
<p><br/> If columns are renamed, the new ones are determined by <i>suffix*</i> parameters.</p> <dl> 
<dt><b>suffix0=</b><i>&lt;label&gt;</i></dt> 

</dl>
<p>If the <i>fixcols</i> parameter is set so that input columns are renamed for insertion into the output table, this parameter determines how the renaming is done. It gives a suffix which is appended to all renamed columns from the input table.</p> <dl> 
<dt><b>suffix1=</b><i>&lt;label&gt;</i></dt> 

</dl>
<p>If the <i>fixcols</i> parameter is set so that input columns are renamed for insertion into the output table, this parameter determines how the renaming is done. It gives a suffix which is appended to all renamed columns from the cone result table.</p> <dl> 
<dt><b>db=</b><i>&lt;jdbc-url&gt;</i></dt> 

</dl>
<p>URL which defines a connection to a database. This has the form <i>jdbc:&lt;subprotocol&gt;:&lt;subname&gt;</i> - the details are database- and driver-dependent. Consult Sun's JDBC documentation and that for the particular JDBC driver you are using for details. Note that the relevant driver class will need to be on your classpath and referenced in the <i>jdbc.drivers</i> system property as well for the connection to be made.</p> <dl> 
<dt><b>user=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>User name for logging in to SQL database. Defaults to the current username.</p> <dl> 
<dt><b>password=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Password for logging in to SQL database.</p> <dl> 
<dt><b>dbtable=</b><i>&lt;table-name&gt;</i></dt> 

</dl>
<p>The name of the table in the SQL database which provides the remote data.</p> <dl> 
<dt><b>dbra=</b><i>&lt;sql-col&gt;</i></dt> 

</dl>
<p>The name of a column in the SQL database table <i>dbtable</i> which gives the right ascension. Units are given by <i>dbunit</i>.</p> <dl> 
<dt><b>dbdec=</b><i>&lt;sql-col&gt;</i></dt> 

</dl>
<p>The name of a column in the SQL database table <i>dbtable</i> which gives the declination. Units are given by <i>dbunit</i>.</p> <dl> 
<dt><b>dbunit=</b><i>deg|rad</i></dt> 

</dl>
<p>Units of the right ascension and declination columns identified in the database table. May be either deg[rees] (the default) or rad[ians].</p> <dl> 
<dt><b>tiling=</b><i>hpx&lt;K&gt;|healpixnest&lt;K&gt;|healpixring&lt;K&gt;|htm&lt;K&gt;</i></dt> 

</dl>
<p>Describes the sky tiling scheme that is in use. One of the following values may be used:</p>

<ul> <li><i>hpxK</i>: alias for <i>healpixnestK</i></li> <li><i>healpixnestK</i>: HEALPix using the Nest scheme at order <i>K</i></li> <li><i>healpixringK</i>: HEALPix using the Ring scheme at order <i>K</i></li> <li><i>htmK</i>: Hierarchical Triangular Mesh at level <i>K</i></li>
</ul>
<p><br/> So for instance <i>hpx5</i> or <i>healpixnest5</i> would both indicate the HEALPix NEST tiling scheme at order 5.</p><p>At level K, there are 12*4^K HEALPix pixels, or 8*4^K HTM pixels on the sky. More information about these tiling schemes can be found at the HEALPix and HTM web sites.</p>
 <dl> 
<dt><b>dbtile=</b><i>&lt;sql-col&gt;</i></dt> 

</dl>
<p>The name of a column in the SQL database table <i>dbtable</i> which contains a sky tiling pixel index. The tiling scheme is given by the tiling parameter. Use of a tiling column is optional, but if present (and if the column is indexed in the database table) it may serve to speed up searches. Set to null if the database table contains no tiling column or if you do not wish to use one.</p> <dl> 
<dt><b>selectcols=</b><i>&lt;sql-cols&gt;</i></dt> 

</dl>
<p>An SQL expression for the list of columns to be selected from the table in the database. A value of &quot;<i>*</i>&quot; retrieves all columns.</p> <dl> 
<dt><b>where=</b><i>&lt;sql-condition&gt;</i></dt> 

</dl>
<p>An SQL expression further limiting the rows to be selected from the database. This will be combined with the constraints on position implied by the cone search centres and radii. The value of this parameter should just be a condition, it should not contain the <i>WHERE</i> keyword. A null value indicates no additional criteria.</p> <dl> 
<dt><b>preparesql=</b><i>true|false</i></dt> 

</dl>
<p>If true, the JDBC connection will use <i>PreparedStatement</i>s for the SQL SELECTs otherwise it will use simple <i>Statement</i>s. This is a tuning parameter and affects only performance. On some database/driver combinations it's a lot faster set false (the default); on others it may be faster, who knows?</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

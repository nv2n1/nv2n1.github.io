---
title: "stilts-coneskymatch(1)"
name: "stilts-coneskymatch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-coneskymatch/"
description: "stilts-coneskymatch – Crossmatches table on sky position against remote cone service"
---

<p>stilts-coneskymatch – Crossmatches table on sky position against remote cone service</p> <h2>SYNOPSIS</h2>
<pre><code>stilts coneskymatch [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [ra=&lt;expr&gt;] [dec=&lt;expr&gt;] [sr=&lt;expr/deg&gt;] [find=best|all|each] [usefoot=true|false] [footnside=&lt;int-value&gt;] [copycols=&lt;colid-list&gt;] [scorecol=&lt;col-name&gt;] [parallel=&lt;n&gt;] [erract=abort|ignore|retry|retry&lt;n&gt;] [ostream=true|false] [fixcols=none|dups|all] [suffix0=&lt;label&gt;] [suffix1=&lt;label&gt;] [servicetype=cone|ssa|sia1|sia2|sia] [serviceurl=&lt;url-value&gt;] [verb=1|2|3] [dataformat=&lt;value&gt;] [emptyok=true|false] [compress=true|false]</code></pre><h2>DESCRIPTION</h2>
<p>Note: this command is very inefficient for large tables, and in most cases <i>cdsskymatch</i> or <i>tapskymatch</i> provide better alternatives.</p>

<p><i>coneskymatch</i> is a utility which performs a cone search-like query to a remote server for each row of an input table. Each of these queries returns a table with one row for each item held by the server in the region of sky represented by the input row. The results of all the queries are then concatenated into one big output table which is the output of this command.</p>

<p>The type of virtual observatory service queried is determined by the <i>servicetype</i> parameter. Typically it will be a Cone Search service, which queries a remote catalogue for astronomical objects or sources in a particular region. However, you can also query Simple Image Access and Simple Spectral Access services in just the same way, to return tables of available image and spectral resources in the relevant regions.</p>

<p>The identity of the server to query is given by the <i>serviceurl</i> parameter. Some advice about how to locate URLs for suitable services is given in SUN/256.</p>

<p>The effect of this command is like doing a positional crossmatch where one of the catalogues is local and the other is remote and exposes its data via a cone search/SIA/SSA service. Because of both the network communication and the necessarily naive crossmatching algorithm (which scales linearly with the size of the local catalogue) however, it is only suitable if the local catalogue has a reasonably small number of rows, unless you are prepared to wait a long time.</p>

<p>The <i>parallel</i> parameter allows you to perform multiple cone searches concurrently, so that instead of completing the first cone search, then the second, then the third, the program can be executing a number of them at once. This can speed up operation considerably, especially in the face of network latency, but beware that submitting a very large number of queries simultaneously to the same server may overload it, resulting in some combination of failed queries, ultimately slower runtimes, and unpopularity with server admins. Best to start with a low parallelism and cautiously increase it to see whether there are gains in performance.</p>

<p>Note that when running, <i>coneskymatch</i> can generate a lot of WARNING messages. Most of these are complaining about badly formed VOTables being returned from the cone search services. STILTS does its best to work out what the service responses mean in this case, and usually makes a good enough job of it.</p>

<p>Note: this task was known as <i>multicone</i> in its experimental form in STILTS v1.2 and v1.3.</p>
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
<p>Right ascension in degrees in the ICRS coordinate system for the position of each row of the input table. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
<dt><b>dec=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Declination in degrees in the ICRS coordinate system for the position of each row of the input table. This may simply be a column name, or it may be an algebraic expression calculated from columns as explained in SUN/256. If left blank, an attempt is made to guess from UCDs, column names and unit annotations what expression to use.</p> <dl> 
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
<dt><b>parallel=</b><i>&lt;n&gt;</i></dt> 

</dl>
<p>Allows multiple cone searches to be performed concurrently. If set to the default value, 1, the cone query corresponding to the first row of the input table will be dispatched, when that is completed the query corresponding to the second row will be dispatched, and so on. If set to <i>&lt;n&gt;</i>, then queries will be overlapped in such a way that up to approximately <i>&lt;n&gt;</i> may be running at any one time.</p><p>Whether increasing <i>&lt;n&gt;</i> is a good idea, and what might be a sensible maximum value, depends on the characteristics of the service being queried. In particular, setting it to too large a number may overload the service resulting in some combination of failed queries, ultimately slower runtimes, and unpopularity with server admins.</p>
<p>The maximum value permitted for this parameter by default is 5. This limit may be raised by use of the service.maxparallel system property but use that option with great care since you may overload services and make yourself unpopular with data centre admins. As a rule, you should only increase this value if you have obtained permission from the data centres whose services on which you will be using the increased parallelism.</p>
 <dl> 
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
<dt><b>servicetype=</b><i>cone|ssa|sia1|sia2|sia</i></dt> 

</dl>
<p>Selects the type of data access service to contact. Most commonly this will be the Cone Search service itself, but there are one or two other possibilities:</p>

<ul> <li><i>cone</i>: Cone Search protocol - returns a table of objects found near each location. See Cone Search standard.</li> <li><i>ssa</i>: Simple Spectral Access protocol - returns a table of spectra near each location. See SSA standard.</li> <li><i>sia1</i>: Simple Image Access protocol version 1 - returns a table of images near each location. See SIA 1.0 standard.</li> <li><i>sia2</i>: Simple Image Access protocol version 2 - returns a table of images near each location. See SIA 2.0 standard.</li> <li><i>sia</i>: alias for <i>sia</i></li>
</ul> 
 <dl> 
<dt><b>serviceurl=</b><i>&lt;url-value&gt;</i></dt> 

</dl>
<p>The base part of a URL which defines the queries to be made. Additional parameters will be appended to this using CGI syntax (&quot;<i>name=value</i>&quot;, separated by '&amp;' characters). If this value does not end in either a '?' or a '&amp;', one will be added as appropriate.</p><p>See SUN/256 for discussion of how to locate service URLs corresponding to given datasets.</p>
 <dl> 
<dt><b>verb=</b><i>1|2|3</i></dt> 

</dl>
<p>Verbosity level of the tables returned by the query service. A value of 1 indicates the bare minimum and 3 indicates all available information.</p> <dl> 
<dt><b>dataformat=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Indicates the format of data objects described in the returned table. The meaning of this is dependent on the value of the <i>servicetype</i> parameter:</p>

<ul> <li><i>servicetype=cone</i>: not used</li> <li><i>servicetype=ssa</i>: gives the MIME type of spectra referenced in the output table, also special values &quot;<i>votable</i>&quot;, &quot;<i>fits</i>&quot;, &quot;<i>compliant</i>&quot;, &quot;<i>graphic</i>&quot;, &quot;<i>all</i>&quot;, and others (value of the SSA FORMAT parameter).</li> <li><i>servicetype=sia1</i>: gives the MIME type required for images/resources referenced in the output table, corresponding to the SIA FORMAT parameter. The special values &quot;<i>GRAPHIC</i>&quot; (all graphics formats) and &quot;<i>ALL</i>&quot; (no restriction) as defined by SIAv1 are also permissible. For SIA version 1 only, this defaults to<i>&quot;image/fits&quot;</i>.</li> <li><i>servicetype=sia2</i>: gives the MIME type required for images/resources referenced in the output table, corresponding to the SIA FORMAT parameter. The special values &quot;<i>GRAPHIC</i>&quot; (all graphics formats) and &quot;<i>ALL</i>&quot; (no restriction) as defined by SIAv1 are also permissible.</li> <li><i>servicetype=sia</i>: gives the MIME type required for images/resources referenced in the output table, corresponding to the SIA FORMAT parameter. The special values &quot;<i>GRAPHIC</i>&quot; (all graphics formats) and &quot;<i>ALL</i>&quot; (no restriction) as defined by SIAv1 are also permissible. For SIA version 1 only, this defaults to<i>&quot;image/fits&quot;</i>.</li>
</ul> 
 <dl> 
<dt><b>emptyok=</b><i>true|false</i></dt> 

</dl>
<p>Whether the table metadata which is returned from a search result with zero rows is to be believed. According to the spirit, though not the letter, of the cone search standard, a cone search service which returns no data ought nevertheless to return the correct column headings. Unfortunately this is not always the case. If this parameter is set <i>true</i>, it is assumed that the service behaves properly in this respect; if it does not an error may result. In that case, set this parameter <i>false</i>. A consequence of setting it false is that in the event of no results being returned, the task will return no table at all, rather than an empty one.</p> <dl> 
<dt><b>compress=</b><i>true|false</i></dt> 

</dl>
<p>If true, the service is requested to provide HTTP-level compression for the response stream (Accept-Encoding header is set to &quot;<i>gzip</i>&quot;, see RFC 2616). This does not guarantee that compression will happen but if the service honours this request it may result in a smaller amount of network traffic at the expense of more processing on the server and client.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

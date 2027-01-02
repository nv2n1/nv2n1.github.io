---
title: "stilts-tapskymatch(1)"
name: "stilts-tapskymatch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tapskymatch/"
description: "stilts-tapskymatch – Crossmatches table on sky position against TAP table"
---

<p>stilts-tapskymatch – Crossmatches table on sky position against TAP table</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tapskymatch [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [inlon=&lt;expr/deg&gt;] [inlat=&lt;expr/deg&gt;] [tapurl=&lt;url-value&gt;] [interface=tap1.0|tap1.1|cap] [auth=true|false] [taptable=&lt;name&gt;] [taplon=&lt;column&gt;] [taplat=&lt;column&gt;] [tapcols=&lt;colname,...&gt;] [sr=&lt;expr/deg&gt;] [find=all|best|each|each-dist] [blocksize=&lt;int-value&gt;] [maxrec=&lt;int-value&gt;] [sync=true|false] [blockmaxrec=&lt;nrow&gt;] [compress=true|false] [fixcols=none|dups|all] [suffixin=&lt;label&gt;] [suffixremote=&lt;label&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>tapskymatch</i> allows you to perform a positional crossmatch of a local table with one held in a remote TAP service, as long as that TAP supports upload queries. This task does three main jobs. First, it prepares the ADQL queries and TAP negotiations for you so that you don't need to remember the syntax for performing positional crossmatches against a TAP service. Second, it organises data transfer so that only those columns required (basically the positional ones) are transmitted to and from the service, to save on bandwidth. And third it divides the job up into chunks, so that the TAP service only has to perform a manageable-sized query at a time. If the job is large this chunking can be useful to monitor progress of the job, and it also allows you to perform a match which would otherwise hit the upload or output limits imposed by the service.</p>

<p>The positional match may be done in any spherical coordinate system, it's up to the user to ensure that the same coordinates are provided for the local and remote tables.</p>

<p>Note that <i>cdsskymatch</i> provides similar functionality by accessing a different external service, which is usually much faster; if the table you wish to match is part of the VizieR database, you may wish to use that command instead.</p>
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
<dt><b>inlon=</b><i>&lt;expr/deg&gt;</i></dt> 

</dl>
<p>Longitude in degrees for the position of each row in the input table. This may simply be a column name, or it may be an algebraic expression as explained in SUN/256. The coordinate system must match that used for the coordinates in the remote table.</p> <dl> 
<dt><b>inlat=</b><i>&lt;expr/deg&gt;</i></dt> 

</dl>
<p>Longitude in degrees for the position of each row in the input table. This may simply be a column name, or it may be an algebraic expression as explained in SUN/256. The coordinate system must match that used for the coordinates in the remote table.</p> <dl> 
<dt><b>tapurl=</b><i>&lt;url-value&gt;</i></dt> 

</dl>
<p>The base URL of a Table Access Protocol service. This is the bare URL without a trailing &quot;/[a]sync&quot;.</p><p>In the usual case, the default values of the various endpoints (sync and async query submission, tables metadata, service-provided examples etc) use this URL as a parent and append standard sub-paths.</p>
<p>In some cases however, determination of the endpoints is more complicated, as determined by the <i>interface</i> parameter which may cause endpoints to be read from the capabilities document at <i>tapurl/capabilities</i>, and by other endpoint-specific parameters (<i>syncurl</i>, <i>asyncurl</i>, <i>tablesurl</i>, <i>capabilitiesurl</i>, <i>availabilityurl</i>, <i>examplesurl</i>) for fine tuning.</p>
 <dl> 
<dt><b>interface=</b><i>tap1.0|tap1.1|cap</i></dt> 

</dl>
<p>Defines how the service endpoints and the version of the TAP protocol to use for queries is determined. This may take one of the following (case-insensitive) values:</p>

<ul> <li><i>TAP1.0</i>: The standard TAP endpoints are used, without examining the service's capabilities document. The service is queried using version 1.0 of the TAP protocol.</li> <li><i>TAP1.1</i>: The standard TAP endpoints are used, without examining the service's capabilities document. The service is queried using version 1.1 of the TAP protocol.</li> <li><i>cap</i>: The service's capabilities document is examined, and the endpoints listed there are used.</li>
</ul> 
<p>The capabilities document, if used, is read from <i>tapurl</i>/capabilities unless the <i>capabilitiesurl</i> parameter is defined, in which case that is used.</p>
<p>The baseline value of all the TAP service endpoints (<i>sync</i>, <i>async</i>, <i>tables</i>, <i>capabilities</i>, <i>examples</i>) are determined by this parameter, but each of those endpoint values may be overridden individually by other endpoint-specific parameters (<i>syncurl</i>, <i>asyncurl</i>, <i>tablesurl</i>, <i>capabilitiesurl</i>, <i>availabilityurl</i>, <i>examplesurl</i>)</p>
<p>For default (unauthenticated) access, the default value is usually suitable.</p>
 <dl> 
<dt><b>auth=</b><i>true|false</i></dt> 

</dl>
<p>If true, then an attempt will be made to authenticate with the TAP service even if anonymous operation is permitted. If the service offers authentication, you will be asked for credentials.</p><p>To use this option in non-interactive contexts, you may want to use the <i>auth.username</i> and <i>auth.password</i> system properties.</p>
 <dl> 
<dt><b>taptable=</b><i>&lt;name&gt;</i></dt> 

</dl>
<p>Name of the table in the given TAP service against which the matching will be performed.</p> <dl> 
<dt><b>taplon=</b><i>&lt;column&gt;</i></dt> 

</dl>
<p>Longitude in degrees for the position of each row in the remote table. This is an ADQL expression interpreted within the TAP service, typically just a column name. The coordinate system must match that used for the input table.</p> <dl> 
<dt><b>taplat=</b><i>&lt;column&gt;</i></dt> 

</dl>
<p>Latitude in degrees for the position of each row in the remote table. This is an ADQL expression interpreted within the TAP service, typically just a column name. The coordinate system must match that used for the input table.</p> <dl> 
<dt><b>tapcols=</b><i>&lt;colname,...&gt;</i></dt> 

</dl>
<p>Comma-separated list of column names to retrieve from the remote table. If no value is supplied (the default), all columns from the remote table will be returned.</p> <dl> 
<dt><b>sr=</b><i>&lt;expr/deg&gt;</i></dt> 

</dl>
<p>Maximum distance in degrees from the local table (lat,lon) position at which counterparts from the remote table will be identified. This is an ADQL expression interpreted within the TAP service, so it may be a constant value or may involve columns in the remote table.</p> <dl> 
<dt><b>find=</b><i>all|best|each|each-dist</i></dt> 

</dl>
<p>Determines which pair matches are included in the result.</p>

<ul> <li><i>all</i>: All matches</li> <li><i>best</i>: Matched rows, best remote row for each input row</li> <li><i>each</i>: One row per input row, contains best remote match or blank</li> <li><i>each-dist</i>: One row per input row, column giving distance only for best match</li>
</ul>
<p><br/> Note only the <i>all</i> mode is symmetric between the two tables.</p> <dl> 
<dt><b>blocksize=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>The number of rows uploaded in each TAP query. TAP services may have limits on the number of rows in a table uploaded for matching. This command can therefore break up input tables into blocks and make a number of individual TAP queries to generate the result. This parameter controls the maximum number of rows uploaded in each individual request. For an input table with fewer rows than this value, the whole thing is done as a single query.</p> <dl> 
<dt><b>maxrec=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Limit to the number of rows resulting from this operation. If the value is negative (the default) no limit is imposed. Note however that there can be truncation of the result if the number of records returned from a single chunk exceeds limits imposed by the service.</p> <dl> 
<dt><b>sync=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether the TAP queries are submitted in synchronous or asynchronous mode. Since this command uses chunking to keep requests to a reasonable size, hopefully requests will not take too long to execute, therefore the default is synchronous (true).</p> <dl> 
<dt><b>blockmaxrec=</b><i>&lt;nrow&gt;</i></dt> 

</dl>
<p>Sets the MAXREC parameter passed to the TAP service for each uploaded block. This allows you to request that the service overrides its default limit for the number of rows output from a single query. The service may still impose some &quot;hard&quot; limit beyond which the output row count cannot be increased.</p><p>Note this differs from the <i>maxrec</i> parameter, which gives the maximum total number of rows to be returned from this command.</p>
 <dl> 
<dt><b>compress=</b><i>true|false</i></dt> 

</dl>
<p>If true, the service is requested to provide HTTP-level compression for the response stream (Accept-Encoding header is set to &quot;<i>gzip</i>&quot;, see RFC 2616). This does not guarantee that compression will happen but if the service honours this request it may result in a smaller amount of network traffic at the expense of more processing on the server and client.</p> <dl> 
<dt><b>fixcols=</b><i>none|dups|all</i></dt> 

</dl>
<p>Determines how input columns are renamed before use in the output table. The choices are:</p>

<ul> <li><i>none</i>: columns are not renamed</li> <li><i>dups</i>: columns which would otherwise have duplicate names in the output will be renamed to indicate which table they came from</li> <li><i>all</i>: all columns will be renamed to indicate which table they came from</li>
</ul>
<p><br/> If columns are renamed, the new ones are determined by <i>suffix*</i> parameters.</p> <dl> 
<dt><b>suffixin=</b><i>&lt;label&gt;</i></dt> 

</dl>
<p>If the <i>fixcols</i> parameter is set so that input columns are renamed for insertion into the output table, this parameter determines how the renaming is done. It gives a suffix which is appended to all renamed columns from the input table.</p> <dl> 
<dt><b>suffixremote=</b><i>&lt;label&gt;</i></dt> 

</dl>
<p>If the <i>fixcols</i> parameter is set so that input columns are renamed for insertion into the output table, this parameter determines how the renaming is done. It gives a suffix which is appended to all renamed columns from the TAP result table.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

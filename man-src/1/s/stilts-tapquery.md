---
title: "stilts-tapquery(1)"
name: "stilts-tapquery"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tapquery/"
description: "stilts-tapquery – Queries a Table Access Protocol server"
---

<p>stilts-tapquery – Queries a Table Access Protocol server</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tapquery [nupload=&lt;count&gt;] [ufmtN=&lt;in-format&gt;] [uploadN=&lt;tableN&gt;] [ucmdN=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [upnameN=&lt;adql-identifier&gt;] [tapurl=&lt;url-value&gt;] [interface=tap1.0|tap1.1|cap] [auth=true|false] [adql=&lt;query-text&gt;] [parse=true|false] [sync=true|false] [maxrec=&lt;nrow&gt;] [destruction=&lt;iso8601&gt;] [executionduration=&lt;seconds&gt;] [compress=true|false] [upvotformat=TABLEDATA|BINARY|BINARY2] [language=&lt;lang-name&gt;] [poll=&lt;millisec&gt;] [progress=true|false] [delete=finished|never|always|now]</code></pre><h2>DESCRIPTION</h2>
<p><i>tapquery</i> can query remote databases using the Table Access Protocol (TAP) services by submitting Astronomical Data Query Language (ADQL) queries to them and retrieving the results. TAP and ADQL are Virtual Observatory protocols.</p>

<p>Queries can be submitted in either synchronous or asynchronous mode, as determined by the <i>sync</i> parameter. In asynchronous mode, if the query has not been deleted by the time the command exits (see the <i>delete</i> parameter), the result can be picked up at a later stage using the <i>tapresume</i> command.</p>

<p>Table uploads are supported, so it is possible (if the service supports this functionality), to upload a local table to the remote database, perform a query involving it, such as a join with a remote table of some sort, and receive the result. This powerful facility gives you crossmatches between local and remote tables.</p>

<p>For services that require authentication, you will need to supply your credentials as described in SUN/256. Otherwise, queries will be submitted anonymously by default, but you can force a login attempt to services with optional authentication by setting <i>auth=true</i>.</p>

<p>This command does not provide any facility for querying the service for either table or capability metadata, so you will need to know about the service capabilities and database structure from some other source (possibly TOPCAT).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>nupload=</b><i>&lt;count&gt;</i></dt> 

</dl>
<p>The number of upload tables for this task. For each of the upload tables N there will be associated parameters <i>ufmtN</i>, <i>uploadN</i> and <i>ucmdN</i>.</p> <dl> 
<dt><b>ufmtN=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of upload table #N as specified by parameter <i>uploadN</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>uploadN=</b><i>&lt;tableN&gt;</i></dt> 

</dl>
<p>The location of upload table #N. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ufmtN</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>ucmdN=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on upload table #N as specified by parameter <i>uploadN</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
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
<dt><b>upnameN=</b><i>&lt;adql-identifier&gt;</i></dt> 

</dl>
<p>Identifier to use in server-side expressions for uploaded table #N. In ADQL expressions, the table should be referred to as &quot;<i>TAP_UPLOAD.&lt;label&gt;</i>&quot;.</p><p>The value must syntactically be an ADQL identifier (<i>[A-Za-z][A-Za-z0-9_]*</i>).</p>
 <dl> 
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
<dt><b>adql=</b><i>&lt;query-text&gt;</i></dt> 

</dl>
<p>Astronomical Data Query Language string specifying the TAP query to execute. ADQL/S resembles SQL, so this string will likely start with &quot;SELECT&quot;.</p> <dl> 
<dt><b>parse=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether an attempt will be made to check the syntax of the ADQL prior to submitting the query. If this is set true, and if a syntax error is found, the task will fail with an error before any attempt is made to submit the query.</p> <dl> 
<dt><b>sync=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether the TAP query is submitted in synchronous or asynchronous mode. Synchronous (<i>true</i>) means that the result is retrieved over the same HTTP connection that the query is submitted from. This is uncomplicated, but means if the query takes a long time it may time out and the results will be lost. Asynchronous (<i>false</i>) means that the job is queued and results may be retrieved later. Normally this command does the necessary waiting around and recovery of the result, though with appropriate settings you can get <i>tapresume</i> to pick it up for you later instead. In most cases <i>false</i> (the default) is preferred.</p> <dl> 
<dt><b>maxrec=</b><i>&lt;nrow&gt;</i></dt> 

</dl>
<p>Sets the requested maximum row count for the result of the query. The service is not obliged to respect this, but in the case that it has a default maximum record count, setting this value may raise the limit. If no value is set, the service's default policy will be used.</p> <dl> 
<dt><b>destruction=</b><i>&lt;iso8601&gt;</i></dt> 

</dl>
<p>Posts an updated value of the UWS DESTRUCTION parameter to the query job before it starts. This only makes sense for asynchronous jobs (<i>sync</i>=false).</p><p>The supplied value should be an ISO-8601-like string, giving the new requested job destruction time. The service is not obliged to honour this request. See UWS v1.0, sec 2.2.3.3.</p>
 <dl> 
<dt><b>executionduration=</b><i>&lt;seconds&gt;</i></dt> 

</dl>
<p>Posts an updated value of the UWS EXECUTIONDURATION parameter to the query job before it starts. This only makes sense for asynchronous jobs (<i>sync</i>=false).</p><p>The supplied value is an integer giving the maximum number of wall-clock seconds for which the job is permitted to execute before being forcibly terminated. A value of zero indicates unlimited duration. The service is not obliged to honour this request. See UWS v1.0, sec 2.2.3.4.</p>
 <dl> 
<dt><b>compress=</b><i>true|false</i></dt> 

</dl>
<p>If true, the service is requested to provide HTTP-level compression for the response stream (Accept-Encoding header is set to &quot;<i>gzip</i>&quot;, see RFC 2616). This does not guarantee that compression will happen but if the service honours this request it may result in a smaller amount of network traffic at the expense of more processing on the server and client.</p> <dl> 
<dt><b>upvotformat=</b><i>TABLEDATA|BINARY|BINARY2</i></dt> 

</dl>
<p>Determines how any uploaded tables will be serialized for transmission to the TAP server. The supplied string is the name of one of the defined VOTable serialization formats. The choice shouldn't affect any results, though it may affect required bandwidth, and some services may (though should not) have non-standard requirements for serialization format.</p> <dl> 
<dt><b>language=</b><i>&lt;lang-name&gt;</i></dt> 

</dl>
<p>Language to use for the ADQL-like query. This will usually be &quot;ADQL&quot; (the default), but may be set to some other value supported by the service, for instance a variant indicating a different ADQL version. Note that at present, setting it to &quot;PQL&quot; is not sufficient to submit a PQL query.</p> <dl> 
<dt><b>poll=</b><i>&lt;millisec&gt;</i></dt> 

</dl>
<p>Interval to wait between polling attempts, in milliseconds. Asynchronous TAP queries can only find out when they are complete by repeatedly polling the server to find out the job's status. This parameter allows you to set how often that happens. Attempts to set it too low (&lt;50) will be rejected on the assumption that you're thinking in seconds.</p> <dl> 
<dt><b>progress=</b><i>true|false</i></dt> 

</dl>
<p>If this parameter is set true, updates on the status of the asynchronous UWS job are reported to standard output as they become available. This parameter is ignored in synchronous mode.</p> <dl> 
<dt><b>delete=</b><i>finished|never|always|now</i></dt> 

</dl>
<p>Determines under what circumstances the UWS job is to be deleted from the server when its data is no longer required. If it is not deleted, then the job is left on the TAP server and it can be accessed via the normal UWS REST endpoints or using <i>tapresume</i> until it is destroyed by the server.</p><p>Possible values:</p> 
<ul> <li><i>finished</i>: delete only if the job finished, successfully or not</li> <li><i>never</i>: do not delete</li> <li><i>always</i>: delete on command exit</li> <li><i>now</i>: delete and return immediately</li>
</ul> 
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

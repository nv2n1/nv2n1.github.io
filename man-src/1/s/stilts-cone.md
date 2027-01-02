---
title: "stilts-cone(1)"
name: "stilts-cone"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-cone/"
description: "stilts-cone – Executes a Cone Search-like query"
---

<p>stilts-cone – Executes a Cone Search-like query</p> <h2>SYNOPSIS</h2>
<pre><code>stilts cone [serviceurl=&lt;url-value&gt;] [lon=&lt;degrees&gt;] [lat=&lt;degrees&gt;] [radius=&lt;degrees&gt;] [skysys=icrs|fk5|fk4|galactic|supergalactic|ecliptic] [servicetype=cone|ssa|sia1|sia2|sia] [verb=1|2|3] [compress=true|false] [dataformat=&lt;value&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>cone</i> is a utility to execute one of the &quot;Simple&quot; positional DAL query operations on a remote server: Simple Cone Search, Simple Image Access (SIA) or Simple Spectral Access (SSA). The job it does is not very complicated: given a base URL for a service of one of these types and values for the central position and radius required, it assembles the query URL in the form required for the relevant protocol, retrieves the result of the query, and turns it into a table which can be operated on with the usual STILTS pipeline operations.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>serviceurl=</b><i>&lt;url-value&gt;</i></dt> 

</dl>
<p>The base part of a URL which defines the query to be made. Additional parameters will be appended to this using CGI syntax (&quot;<i>name=value</i>&quot;, separated by '&amp;' characters). If this value does not end in either a '?' or a '&amp;', one will be added as appropriate.</p> <dl> 
<dt><b>lon=</b><i>&lt;degrees&gt;</i></dt> 

</dl>
<p>Central longitude position for cone search. By default this is the Right Ascension, but depending on the value of the <i>skysys</i> parameter it may be in a different sky system.</p> <dl> 
<dt><b>lat=</b><i>&lt;degrees&gt;</i></dt> 

</dl>
<p>Central latitude position for cone search. By default this is the Declination, but depending on the value of the <i>skysys</i> parameter it may be in a different sky system.</p> <dl> 
<dt><b>radius=</b><i>&lt;degrees&gt;</i></dt> 

</dl>
<p>Search radius in degrees.</p> <dl> 
<dt><b>skysys=</b><i>icrs|fk5|fk4|galactic|supergalactic|ecliptic</i></dt> 

</dl>
<p>Sky coordinate system used to interpret the <i>lon</i> and <i>lat</i> parameters. If the value is ICRS (the default) the provided values are assumed to be Right Ascension and Declination and are sent unchanged; for other values they will be converted from the named system into RA and Dec first.</p> <dl> 
<dt><b>servicetype=</b><i>cone|ssa|sia1|sia2|sia</i></dt> 

</dl>
<p>Selects the type of data access service to contact. Most commonly this will be the Cone Search service itself, but there are one or two other possibilities:</p>

<ul> <li><i>cone</i>: Cone Search protocol - returns a table of objects found near each location. See Cone Search standard.</li> <li><i>ssa</i>: Simple Spectral Access protocol - returns a table of spectra near each location. See SSA standard.</li> <li><i>sia1</i>: Simple Image Access protocol version 1 - returns a table of images near each location. See SIA 1.0 standard.</li> <li><i>sia2</i>: Simple Image Access protocol version 2 - returns a table of images near each location. See SIA 2.0 standard.</li> <li><i>sia</i>: alias for <i>sia</i></li>
</ul> 
 <dl> 
<dt><b>verb=</b><i>1|2|3</i></dt> 

</dl>
<p>Verbosity level of the tables returned by the query service. A value of 1 indicates the bare minimum and 3 indicates all available information.</p> <dl> 
<dt><b>compress=</b><i>true|false</i></dt> 

</dl>
<p>If true, the service is requested to provide HTTP-level compression for the response stream (Accept-Encoding header is set to &quot;<i>gzip</i>&quot;, see RFC 2616). This does not guarantee that compression will happen but if the service honours this request it may result in a smaller amount of network traffic at the expense of more processing on the server and client.</p> <dl> 
<dt><b>dataformat=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Indicates the format of data objects described in the returned table. The meaning of this is dependent on the value of the <i>servicetype</i> parameter:</p>

<ul> <li><i>servicetype=cone</i>: not used</li> <li><i>servicetype=ssa</i>: gives the MIME type of spectra referenced in the output table, also special values &quot;<i>votable</i>&quot;, &quot;<i>fits</i>&quot;, &quot;<i>compliant</i>&quot;, &quot;<i>graphic</i>&quot;, &quot;<i>all</i>&quot;, and others (value of the SSA FORMAT parameter).</li> <li><i>servicetype=sia1</i>: gives the MIME type required for images/resources referenced in the output table, corresponding to the SIA FORMAT parameter. The special values &quot;<i>GRAPHIC</i>&quot; (all graphics formats) and &quot;<i>ALL</i>&quot; (no restriction) as defined by SIAv1 are also permissible. For SIA version 1 only, this defaults to<i>&quot;image/fits&quot;</i>.</li> <li><i>servicetype=sia2</i>: gives the MIME type required for images/resources referenced in the output table, corresponding to the SIA FORMAT parameter. The special values &quot;<i>GRAPHIC</i>&quot; (all graphics formats) and &quot;<i>ALL</i>&quot; (no restriction) as defined by SIAv1 are also permissible.</li> <li><i>servicetype=sia</i>: gives the MIME type required for images/resources referenced in the output table, corresponding to the SIA FORMAT parameter. The special values &quot;<i>GRAPHIC</i>&quot; (all graphics formats) and &quot;<i>ALL</i>&quot; (no restriction) as defined by SIAv1 are also permissible. For SIA version 1 only, this defaults to<i>&quot;image/fits&quot;</i>.</li>
</ul> 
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
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

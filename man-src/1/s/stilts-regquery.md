---
title: "stilts-regquery(1)"
name: "stilts-regquery"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-regquery/"
description: "stilts-regquery – Queries the VO registry"
---

<p>stilts-regquery – Queries the VO registry</p> <h2>SYNOPSIS</h2>
<pre><code>stilts regquery [query=&lt;value&gt;] [regurl=&lt;url-value&gt;] [soapout=&lt;out-file&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>regquery</i> submits a query to the Virtual Observatory registry and returns the result as a table containing all the records which match the condition specified. The resulting table can be written out in any of the supported formats or otherwise processed in the usual ways. Making use of this command requires an understanding of the VOResource schema.</p>

<p>It is important to note that the results of this command give a very much flattened and incomplete view of the results of a full registry query. That is because the contents of an IVOA Registry (see the IVOA Resource Metadata and VOResource documents for more detail) are hierarchical and cannot be faithfully represented in a simple tabular structure. Other superior registry search clients exist; this command is just useful for viewing the results in a rather simplified way which can be represented as a table.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>query=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Text of an ADQL WHERE clause targeted at the VOResource 1.0 schema defining which resource records you wish to retrieve from the registry. Some examples are:</p>

<ul> <li><i>@xsi:type like '%Organisation%'</i></li> <li><i>capability/@standardID = 'ivo://ivoa.net/std/ConeSearch' and title like '%SDSS%'</i></li> <li><i>curation/publisher like 'CDS%' and title like '%galax%'</i></li>
</ul> 
<p>A full description of ADQL syntax and of the VOResource schema is well beyond the scope of this documentation, but in general you want to use <i>&lt;field-name&gt; like '&lt;value&gt;'</i> where '<i>%</i>' is a wildcard character. Logical operators <i>and</i> and <i>or</i> and parentheses can be used to group and combine expressions. To work out the various <i>&lt;field-name&gt;</i>s you need to look at the VOResource 1.0 schema.</p>
 <dl> 
<dt><b>regurl=</b><i>&lt;url-value&gt;</i></dt> 

</dl>
<p>The URL of a SOAP endpoint which provides a VOResource1.0 IVOA registry service. Some known suitable registry endpoints at time of writing are</p>

<ul> <li><i>http://registry.astrogrid.org/astrogrid-registry/services/RegistryQueryv1_0</i></li> <li><i>https://registry.euro-vo.org/services/RegistrySearch</i></li> <li><i>https://vao.stsci.edu/directory/ristandardservice.asmx</i></li>
</ul> 
 <dl> 
<dt><b>soapout=</b><i>&lt;out-file&gt;</i></dt> 

</dl>
<p>If set to a non-null value, this gives the destination for the text of the request and response SOAP messages. The special value &quot;-&quot; indicates standard output.</p> <dl> 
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

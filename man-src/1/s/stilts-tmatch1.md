---
title: "stilts-tmatch1(1)"
name: "stilts-tmatch1"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tmatch1/"
description: "stilts-tmatch1 – Performs a crossmatch internal to a single table"
---

<p>stilts-tmatch1 – Performs a crossmatch internal to a single table</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tmatch1 [matcher=&lt;matcher-name&gt;] [params=&lt;match-params&gt;] [tuning=&lt;tuning-params&gt;] [values=&lt;expr-list&gt;] [action=identify|keep0|keep1|wide2|wideN] [progress=none|log|time|profile] [runner=parallel|parallel&lt;n&gt;|parallel-all|sequential|classic|partest] [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>tmatch1</i> performs efficient and flexible crossmatching between the rows of a single table. It can match rows on the basis of their relative position in the sky, or alternatively using many other criteria such as separation in in some isotropic or anisotropic Cartesian space, identity of a key value, or some combination of these; the full range of match criteria is dicussed in SUN/256.</p>

<p>The basic task performed by the intra-table matcher is to identify groups of rows within the table which match each other. See SUN/256 for an explanation of exactly what consitutes a match group. The result of identifying these groups is expressed as an output table in one of a variety of ways, specified by the <i>action</i> parameter. These options include marking group membership in added columns and eliminating some or all rows which form part of a match group.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>matcher=</b><i>&lt;matcher-name&gt;</i></dt> 

</dl>
<p>Defines the nature of the matching that will be performed. Depending on the name supplied, this may be positional matching using celestial or Cartesian coordinates, exact matching on the value of a string column, or other things. A list and explanation of the available matching algorithms is given in SUN/256. The value supplied for this parameter determines the meanings of the values required by the <i>params</i>, <i>values*</i> and <i>tuning</i> parameter(s).</p> <dl> 
<dt><b>params=</b><i>&lt;match-params&gt;</i></dt> 

</dl>
<p>Determines the parameters of this match. This is typically one or more tolerances such as error radii. It may contain zero or more values; the values that are required depend on the match type selected by the <i>matcher</i> parameter. If it contains multiple values, they must be separated by spaces; values which contain a space can be 'quoted' or &quot;quoted&quot;.</p> <dl> 
<dt><b>tuning=</b><i>&lt;tuning-params&gt;</i></dt> 

</dl>
<p>Tuning values for the matching process, if appropriate. It may contain zero or more values; the values that are permitted depend on the match type selected by the <i>matcher</i> parameter. If it contains multiple values, they must be separated by spaces; values which contain a space can be 'quoted' or &quot;quoted&quot;. If this optional parameter is not supplied, sensible defaults will be chosen.</p> <dl> 
<dt><b>values=</b><i>&lt;expr-list&gt;</i></dt> 

</dl>
<p>Defines the values from the input table which are used to determine whether a match has occurred. These will typically be coordinate values such as RA and Dec and perhaps some per-row error values as well, though exactly what values are required is determined by the kind of match as determined by <i>matcher</i>. Depending on the kind of match, the number and type of the values required will be different. Multiple values should be separated by whitespace; if whitespace occurs within a single value it must be 'quoted' or &quot;quoted&quot;. Elements of the expression list are commonly just column names, but may be algebraic expressions calculated from zero or more columns as explained in SUN/256.</p> <dl> 
<dt><b>action=</b><i>identify|keep0|keep1|wide2|wideN</i></dt> 

</dl>
<p>Determines the form of the table which will be output as a result of the internal match.</p>

<ul> <li><i>identify</i>: The output table is the same as the input table except that it contains two additional columns, <i>GroupID</i> and <i>GroupSize</i>, following the input columns. Each group of rows which matched is assigned a unique integer, recorded in the GroupID column, and the size of each group is recorded in the GroupSize column. Rows which don't match any others (singles) have null values in both these columns.</li> <li><i>keep0</i>: The result is a new table containing only &quot;single&quot; rows, that is ones which don't match any other rows in the table. Any other rows are thrown out.</li> <li><i>keep1</i>: The result is a new table in which only one row (the first in the input table order) from each group of matching ones is retained. A subsequent intra-table match with the same criteria would therefore show no matches.</li> <li><i>wideN</i>: The result is a new &quot;wide&quot; table consisting of matched rows in the input table stacked next to each other. Only groups of exactly N rows in the input table are used to form the output table; each row of the output table consists of the columns of the first group member, followed by the columns of the second group member and so on. The output table therefore has N times as many columns as the input table. The column names in the new table have <i>_1</i>, <i>_2</i>, ... appended to them to avoid duplication.</li>
</ul> 
 <dl> 
<dt><b>progress=</b><i>none|log|time|profile</i></dt> 

</dl>
<p>Determines whether information on progress of the match should be output to the standard error stream as it progresses. For lengthy matches this is a useful reassurance and can give guidance about how much longer it will take. It can also be useful as a performance diagnostic.</p><p>The options are:</p> 
<ul> <li><i>none</i>: no progress is shown</li> <li><i>log</i>: progress information is shown</li> <li><i>time</i>: progress information and some time profiling information is shown</li> <li><i>profile</i>: progress information and limited time/memory profiling information are shown</li>
</ul> 
 <dl> 
<dt><b>runner=</b><i>parallel|parallel&lt;n&gt;|parallel-all|sequential|classic|partest</i></dt> 

</dl>
<p>Selects the threading implementation. The options are currently:</p>

<ul> <li><i>parallel</i>: uses multithreaded implementation for large tables, with default parallelism, which is the smaller of 6 and the number of available processors</li> <li><i>parallel&lt;n&gt;</i>: uses multithreaded implementation for large tables, with parallelism given by the supplied value <i>&lt;n&gt;</i></li> <li><i>parallel-all</i>: uses multithreaded implementation for large tables, with a parallelism given by the number of available processors</li> <li><i>sequential</i>: uses multithreaded implementation but with only a single thread</li> <li><i>classic</i>: uses legacy sequential implementation</li> <li><i>partest</i>: uses multithreaded implementation even when tables are small</li>
</ul>
<p><br/> The <i>parallel*</i> options should normally run faster than <i>sequential</i> or <i>classic</i> (which are provided mainly for testing purposes), at least for large matches and where multiple processing cores are available.</p><p>The default value &quot;<i>parallel</i>&quot; is currently limited to a parallelism of 6 since larger values yield diminishing returns given that some parts of the matching algorithms run sequentially (Amdahl's Law), and using too many threads can sometimes end up doing more work or impacting on other operations on the same machine. But you can experiment with other concurrencies, e.g. &quot;<i>parallel16</i>&quot; to run on 16 cores (if available) or &quot;<i>parallel-all</i>&quot; to run on all available cores.</p>
<p>The value of this parameter should make no difference to the matching results. If you notice any discrepancies <b>please report them</b>.</p>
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
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

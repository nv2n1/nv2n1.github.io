---
title: "stilts-tgroup(1)"
name: "stilts-tgroup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tgroup/"
description: "stilts-tgroup – Calculates aggregate functions on groups of rows"
---

<p>stilts-tgroup – Calculates aggregate functions on groups of rows</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tgroup [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [keys=&lt;expr&gt; ...] [aggcols=&lt;expr&gt;;&lt;aggregator&gt;[;&lt;name&gt;] ...] [runner=sequential|parallel|parallel&lt;n&gt;|partest] [sort=true|false] [cache=true|false]</code></pre><h2>DESCRIPTION</h2>
<p><i>tgroup</i> identifies groups of rows in a table based on the values in a given column or columns, and calculates statistical quantities or otherwise collapses down the multiple values from other columns into single values representing each group. It does the same job as a <i>SELECT ... GROUP BY</i> statement with aggregate functions in ADQL/SQL.</p>

<p>The <i>keys</i> parameter defines how input rows are grouped, and the <i>aggcols</i> parameter defines what quantities to aggregate from the rows in each group. <i>keys</i> specifies one or more values (column names or expresssions) that must be the same for rows grouped together, while <i>aggcols</i> specifies zero or more columns to be added based on the content of rows in each group. The output table therefore contains one column for each entry in <i>keys</i> and one column for each entry in <i>aggcols</i>, and has one row for each group identified.</p>

<p>This command can therefore be used to count rows or calculate statistical quantities per group. A number of statistical aggregation methods are provided such as mean, median, minimum, maximum etc. For more specialised requirements, for instance quantiles or custom statistics, you can also use the array aggregators which generate an array containing all of the values in the group, and operate on the resulting column using one of the functions in the Arrays class.</p>

<p>By way of comparison, the <i>tgroup</i> invocation: stilts tgroup in=t keys=&quot;year detector&quot; aggcols=&quot;0;count;num gmag;min;min_gmag gmag;mean&quot; corresponds roughly to the ADQL query: SELECT COUNT(*) AS num, MIN(gmag) AS min_gmag, MEAN(gmag), FROM t GROUP BY year, detector</p>

<p>See also the <i>tgridmap</i> and <i>tskymap</i> commands, which provide similar functionality where the grouping is over evenly spaced numeric/coordinate values.</p>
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
<dt><b>keys=</b><i>&lt;expr&gt; ...</i></dt> 

</dl>
<p>List of one or more space-separated words defining the groups within which aggregation should be done. Each word can be a column name or an expression using the expression language. Each expression will appear as one of the columns in the output table. This list corresponds to the contents of an ADQL/SQL <i>GROUP BY</i> clause.</p> <dl> 
<dt><b>aggcols=</b><i>&lt;expr&gt;;&lt;aggregator&gt;[;&lt;name&gt;] ...</i></dt> 

</dl>
<p>Defines the aggregate quantities to be calculated for each group of input rows. Each quantity is defined by one entry in this list; entries are space-separated, or can be given by multiple instances of this parameter on the command line.</p><p>Each entry is composed of two or three tokens, separated by semicolon (&quot;<i>;</i>&quot;) characters:</p> 
<ul> <li><i>&lt;expr&gt;</i>: (required) column name, or expression using the expression language, for the quantity to be aggregated</li> <li><i>&lt;aggregator&gt;</i>: (required) aggregation method</li> <li><i>&lt;name&gt;</i>: (optional) name of output column; if omitted, a name based on the <i>&lt;expr&gt;</i> value will be used</li>
</ul> 
<p>The available <i>&lt;aggregator&gt;</i> values are as follows:</p> 
<ul> <li><i>count</i>: counts the number of rows</li> <li><i>ngood</i>: counts the number of non-blank items</li> <li><i>sum</i>: the sum of all the combined values per bin</li> <li><i>mean</i>: the mean of the combined values</li> <li><i>median</i>: the median</li> <li><i>stdev</i>: the sample standard deviation of the combined values</li> <li><i>stdev-pop</i>: the population standard deviation of the combined values</li> <li><i>max</i>: records the maximum value</li> <li><i>min</i>: records the minimum value</li> <li><i>array</i>: collects all non-blank values into an array</li> <li><i>array-withblanks</i>: collects all values into an array; blank values are represented as zero for integers</li> <li><i>count-long</i>: counts the number of rows, works for &gt;2 billion</li> <li><i>ngood-long</i>: counts the number of non-blank items, works for &gt;2 billion</li> <li><i>Q.nnn</i>: quantile nnn (e.g. Q.05 is the fifth percentile)</li>
</ul> 
 <dl> 
<dt><b>runner=</b><i>sequential|parallel|parallel&lt;n&gt;|partest</i></dt> 

</dl>
<p>Selects the threading implementation, i.e. to what extent processing is done in parallel. The options are currently:</p>

<ul> <li><i>sequential</i>: runs using only a single thread</li> <li><i>parallel</i>: runs using multiple threads for large tables, with parallelism given by the number of available processors</li> <li><i>parallel&lt;n&gt;</i>: runs using multiple threads for large tables, with parallelism given by the supplied value <i>&lt;n&gt;</i></li> <li><i>partest</i>: runs using multiple threads even when tables are small (only intended for testing purposes)</li>
</ul> 
<p>Using parallel processing can speed up execution considerably; however, depending on the I/O operations required, it can also slow it down by disrupting patterns of disk access. If the content of a file is on a solid state disk, or is already in cache for instance because a similar command has been run recently, then <i>parallel</i> will probably be faster. However, if the data is being read directly from a spinning disk, for instance because the file is too large to fit in RAM, then <i>sequential</i> or <i>parallel&lt;n&gt;</i> with a small <i>&lt;n&gt;</i> may be faster.</p>
<p>The value of this parameter should make only very tiny differences to the output table. If you notice significant discrepancies <b>please report them</b>.</p>
 <dl> 
<dt><b>sort=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether an attempt is made to sort the output table by the values of the <i>keys</i> expressions. This may not be possible if no sort order is defined on the keys.</p><p>In most cases such sorting will be a small overhead on the rest of the work done by this task, so the default is <i>true</i> but if ordering by key is not useful you may save some resources by setting it <i>false</i>. If no sorting is done, the output row order is undefined.</p>
 <dl> 
<dt><b>cache=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether the results of the aggregation operation will be cached in random-access storage before output. This is set true by default, since accessing rows of the calculated table may be somewhat expensive, and most uses of the results will need all of the cells. But if you anticipate making only a small number of accesses to the output table cells, it could be more efficient to set this false.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

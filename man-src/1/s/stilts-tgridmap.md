---
title: "stilts-tgridmap(1)"
name: "stilts-tgridmap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tgridmap/"
description: "stilts-tgridmap – Calculates N-dimensional density maps"
---

<p>stilts-tgridmap – Calculates N-dimensional density maps</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tgridmap [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [coords=&lt;expr&gt; ...] [logs=true|false ...] [bounds=[&lt;lo&gt;]:[&lt;hi&gt;] ...] [binsizes=&lt;size&gt; ...] [nbins=&lt;num&gt; ...] [cols=&lt;expr&gt;[;&lt;combiner&gt;[;&lt;name&gt;]] ...] [combine=sum|sum-per-unit|count|count-per-unit|mean|median|Q1|Q3|min|max|stdev|stdev_pop|hit] [sparse=true|false] [runner=sequential|parallel|parallel&lt;n&gt;|partest]</code></pre><h2>DESCRIPTION</h2>
<p><i>tgridmap</i> scans an input table to create one or more N-dimensional density maps, or equivalently N-dimensional histograms, of the values in an input table, and outputs the result as an, optionally sparse, table containing a row for each grid cell. The maps/histograms can optionally be weighted by some quantity from the input table, and various options such as summing, averaging and counting are available for aggregation of inputs into the output bins.</p>

<p>The supplied <i>coords</i> parameter defines which N numeric columns of the input table form the coordinates of the bin grid, and the <i>cols</i> parameter defines which quantities are aggregated into each bin. Either the <i>binsizes</i> or <i>nbins</i> parameter must be supplied to define the extents of the bins on each axis. The output table contains a row for each bin, with columns giving the central (and upper/lower bound) values of each grid coordinate, and a column for each aggregated value. The rows are output in first-coordinate-slowest sequence, and the <i>sparse</i> parameter determines whether a row is written for every cell in the hypercube defined by the grid dimensions, or only for those cells with non-blank data.</p>

<p>The tabular form of the output may not be the most appropriate or compact way to write a density map, especially for multi-dimensional grids, but it means the output can be manipulated later by other STILTS commands or by TOPCAT. To do a similar job with more compact output, see <i>tcube</i>. See also <i>tskymap</i>, which does the same thing for sky geometry (and is probably a better choice if you find yourself accumulating onto a longitude-latitude grid).</p>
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
<dt><b>coords=</b><i>&lt;expr&gt; ...</i></dt> 

</dl>
<p>Defines the dimensions of the grid over which accumulation will take place. The form of this value is a space-separated list of words each giving a column name or algebraic expression defining one of the dimensions of the output grid. For a 1-dimensional histogram, only one value is required.</p> <dl> 
<dt><b>logs=</b><i>true|false ...</i></dt> 

</dl>
<p>Determines whether each coordinate axis is linear or logarithmic. By default the grid axes are linear, but if this parameter is supplied with one or more true values, the bins on the corresponding axes are assigned logarithmically instead.</p><p>If supplied, this parameter must have the same number of words as the <i>coords</i> parameter.</p>
 <dl> 
<dt><b>bounds=</b><i>[&lt;lo&gt;]:[&lt;hi&gt;] ...</i></dt> 

</dl>
<p>Gives the bounds for each dimension of the cube in data coordinates. The form of the value is a space-separated list of words, each giving an optional lower bound, then a colon, then an optional upper bound, for instance &quot;1:100 0:20&quot; to represent a range for two-dimensional output between 1 and 100 of the first coordinate (table column) and between 0 and 20 for the second. Either or both numbers may be omitted to indicate that the bounds should be determined automatically by assessing the range of the data in the table. A null value for the parameter indicates that all bounds should be determined automatically for all the dimensions.</p><p>If any of the bounds need to be determined automatically in this way, two passes through the data will be required, the first to determine bounds and the second to calculate the map.</p>
<p>If supplied, this parameter must have the same number of words as the <i>coords</i> parameter.</p>
 <dl> 
<dt><b>binsizes=</b><i>&lt;size&gt; ...</i></dt> 

</dl>
<p>Gives the extent of of the data bins in each dimension in data coordinates. The form of the value is a space-separated list of values, giving a list of extents for the first, second, ... dimension. Either this parameter or the <i>nbins</i> parameter must be supplied.</p><p>If supplied, this parameter must have the same number of words as the <i>coords</i> parameter.</p>
 <dl> 
<dt><b>nbins=</b><i>&lt;num&gt; ...</i></dt> 

</dl>
<p>Gives the approximate number of bins in each dimension. The form of the value is a space-separated list of integers, giving the number of bins for the output histogram in the first, second, ... dimension. An attempt is made to use round numbers for bin sizes so the bin counts may not be exactly as specified. Either this parameter or the <i>binsizes</i> parameter must be supplied.</p><p>If supplied, this parameter must have the same number of words as the <i>coords</i> parameter.</p>
 <dl> 
<dt><b>cols=</b><i>&lt;expr&gt;[;&lt;combiner&gt;[;&lt;name&gt;]] ...</i></dt> 

</dl>
<p>Defines the quantities to be calculated. The value is a space-separated list of items, one for each aggregated column in the output table.</p><p>Each item is composed of one, two or three tokens, separated by semicolon (&quot;<i>;</i>&quot;) characters:</p> 
<ul> <li><i>&lt;expr&gt;</i>: (required) column name or expression using the expression language for the quantity to be aggregated.</li> <li><i>&lt;combiner&gt;</i>: (optional) combination method, using the same options as for the <i>combine</i> parameter. If omitted, the value specified for that parameter will be used.</li> <li><i>&lt;name&gt;</i>: (optional) name of output column; if omitted, the <i>&lt;expr&gt;</i> value (perhaps somewhat sanitised) will be used.</li>
</ul>
<p><br/> It is often sufficient just to supply a space-separated list of input table column names for this parameter, but the additional syntax may be required for instance if it's required to calculate both a sum and mean of the same input column.</p><p>The default value is &quot;<i>1;count;COUNT</i>&quot; which simply provides an unweighted histogram, i.e. a count of the rows in each bin (aggregation of the value &quot;<i>1</i>&quot; using the combination method &quot;<i>count</i>&quot;, yielding an output column named &quot;<i>COUNT</i>&quot;).</p>
 <dl> 
<dt><b>combine=</b><i>sum|sum-per-unit|count|count-per-unit|mean|median|Q1|Q3|min|max|stdev|stdev_pop|hit</i></dt> 

</dl>
<p>Defines the default way that values contributing to the same density map bin are combined together to produce the value assigned to that bin. Possible values are:</p>

<ul> <li><i>sum</i>: the sum of all the combined values per bin</li> <li><i>sum-per-unit</i>: the sum of all the combined values per unit of bin size</li> <li><i>count</i>: the number of non-blank values per bin (weight is ignored)</li> <li><i>count-per-unit</i>: the number of non-blank values per unit of bin size (weight is ignored)</li> <li><i>mean</i>: the mean of the combined values</li> <li><i>median</i>: the median</li> <li><i>Q1</i>: first quartile</li> <li><i>Q3</i>: third quartile</li> <li><i>min</i>: the minimum of all the combined values</li> <li><i>max</i>: the maximum of all the combined values</li> <li><i>stdev</i>: the sample standard deviation of the combined values</li> <li><i>stdev_pop</i>: the population standard deviation of the combined values</li> <li><i>hit</i>: 1 if any values present, NaN otherwise (weight is ignored)</li> <li><i>Q.nnn</i>: quantile nnn (e.g. Q.05 is the fifth percentile)</li>
</ul> 
<p>Note this value may be overridden on a per-column basis by the <i>cols</i> parameter.</p>
 <dl> 
<dt><b>sparse=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether a row is written for every cell in the defined grid, or only for those cells in which data appears in the input. The result will usually be more compact if this is set false, but if you want to compare results from different runs it may be convenient to set it true.</p> <dl> 
<dt><b>runner=</b><i>sequential|parallel|parallel&lt;n&gt;|partest</i></dt> 

</dl>
<p>Selects the threading implementation, i.e. to what extent processing is done in parallel. The options are currently:</p>

<ul> <li><i>sequential</i>: runs using only a single thread</li> <li><i>parallel</i>: runs using multiple threads for large tables, with parallelism given by the number of available processors</li> <li><i>parallel&lt;n&gt;</i>: runs using multiple threads for large tables, with parallelism given by the supplied value <i>&lt;n&gt;</i></li> <li><i>partest</i>: runs using multiple threads even when tables are small (only intended for testing purposes)</li>
</ul> 
<p>Using parallel processing can speed up execution considerably; however, depending on the I/O operations required, it can also slow it down by disrupting patterns of disk access. If the content of a file is on a solid state disk, or is already in cache for instance because a similar command has been run recently, then <i>parallel</i> will probably be faster. However, if the data is being read directly from a spinning disk, for instance because the file is too large to fit in RAM, then <i>sequential</i> or <i>parallel&lt;n&gt;</i> with a small <i>&lt;n&gt;</i> may be faster.</p>
<p>The value of this parameter should make only very tiny differences to the output table. If you notice significant discrepancies <b>please report them</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

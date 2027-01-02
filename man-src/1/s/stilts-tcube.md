---
title: "stilts-tcube(1)"
name: "stilts-tcube"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tcube/"
description: "stilts-tcube – Calculates N-dimensional histograms"
---

<p>stilts-tcube – Calculates N-dimensional histograms</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tcube [cols=&lt;expr&gt; ... ...] [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [bounds=[&lt;lo&gt;]:[&lt;hi&gt;] ...] [binsizes=&lt;size&gt; ...] [nbins=&lt;num&gt; ...] [combine=sum|sum-per-unit|count|count-per-unit|mean|median|Q1|Q3|min|max|stdev|stdev_pop|hit] [out=&lt;out-file&gt;] [otype=byte|short|int|long|float|double] [scale=&lt;expr&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>tcube</i> constructs an N-dimensional histogram, or density map, from N columns of an input table, and writes it out as an N-dimensional data cube. The parameters you supply define which N numeric columns of the input table you want to use and the dimensions (bounds and pixel sizes) of the output grid, as well as any weighting to be applied to each point and how the weighted quantities in a single bin are to be aggregated together. Each table row then defines a point in N-dimensional space. The program goes through each row, and if the point that row defines falls within the bounds of the output grid you have defined, associates the weight value with the relevant pixel in the output grid. When all the input values have been processed, the weights in each pixel are aggregated according to the requested combination method.</p>

<p>The resulting N-dimensional array, whose pixel values represent an aggregation of the rows associated with that region of the N-dimensional space, is then written out as a FITS file. In one dimension, this gives you a normal histogram of a given variable. In two dimensions it might typically be used to plot the density or weighted density on the sky of objects from a catalogue.</p>

<p>As with some of the other generic table commands, you can perform extensive pre-processing on the input table by use of the <i>icmd</i> parameter before the actual cube counts are calculated.</p>

<p>See also <i>tgridmap</i>, which does a similar job to this command but writes the output in table format.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>cols=</b><i>&lt;expr&gt; ... ...</i></dt> 

</dl>
<p>Columns to use for this task. One or more <i>&lt;expr&gt;</i> elements, separated by spaces, should be given. Each one represents a numeric value from the table, provided as a column name or algebraic expression.</p><p>The number of columns listed in the value of this parameter defines the dimensionality of the output data cube.</p>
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
<dt><b>bounds=</b><i>[&lt;lo&gt;]:[&lt;hi&gt;] ...</i></dt> 

</dl>
<p>Gives the bounds for each dimension of the cube in data coordinates. The form of the value is a space-separated list of words, each giving an optional lower bound, then a colon, then an optional upper bound, for instance &quot;1:100 0:20&quot; to represent a range for two-dimensional output between 1 and 100 of the first coordinate (table column) and between 0 and 20 for the second. Either or both numbers may be omitted to indicate that the bounds should be determined automatically by assessing the range of the data in the table. A null value for the parameter indicates that all bounds should be determined automatically for all the dimensions.</p><p>If any of the bounds need to be determined automatically in this way, two passes through the data will be required, the first to determine bounds and the second to populate the cube.</p>
 <dl> 
<dt><b>binsizes=</b><i>&lt;size&gt; ...</i></dt> 

</dl>
<p>Gives the extent of of the data bins (cube pixels) in each dimension in data coordinates. The form of the value is a space-separated list of values, giving a list of extents for the first, second, ... dimension. Either this parameter or the <i>nbins</i> parameter must be supplied.</p> <dl> 
<dt><b>nbins=</b><i>&lt;num&gt; ...</i></dt> 

</dl>
<p>Gives the number of bins (cube pixels) in each dimension. The form of the value is a space-separated list of integers, giving the number of pixels for the output cube in the first, second, ... dimension. Either this parameter or the <i>binsizes</i> parameter must be supplied.</p> <dl> 
<dt><b>combine=</b><i>sum|sum-per-unit|count|count-per-unit|mean|median|Q1|Q3|min|max|stdev|stdev_pop|hit</i></dt> 

</dl>
<p>Defines how values contributing to the same density map bin are combined together to produce the value assigned to that bin. Possible values are:</p>

<ul> <li><i>sum</i>: the sum of all the combined values per bin</li> <li><i>sum-per-unit</i>: the sum of all the combined values per unit of bin size</li> <li><i>count</i>: the number of non-blank values per bin (weight is ignored)</li> <li><i>count-per-unit</i>: the number of non-blank values per unit of bin size (weight is ignored)</li> <li><i>mean</i>: the mean of the combined values</li> <li><i>median</i>: the median</li> <li><i>Q1</i>: first quartile</li> <li><i>Q3</i>: third quartile</li> <li><i>min</i>: the minimum of all the combined values</li> <li><i>max</i>: the maximum of all the combined values</li> <li><i>stdev</i>: the sample standard deviation of the combined values</li> <li><i>stdev_pop</i>: the population standard deviation of the combined values</li> <li><i>hit</i>: 1 if any values present, NaN otherwise (weight is ignored)</li> <li><i>Q.nnn</i>: quantile nnn (e.g. Q.05 is the fifth percentile)</li>
</ul> 
 <dl> 
<dt><b>out=</b><i>&lt;out-file&gt;</i></dt> 

</dl>
<p>The location of the output file. This is usually a filename to write to. If it is equal to the special value &quot;-&quot; the output will be written to standard output.</p><p>The output cube is currently written as a single-HDU FITS file.</p>
 <dl> 
<dt><b>otype=</b><i>byte|short|int|long|float|double</i></dt> 

</dl>
<p>The type of numeric value which will fill the output array. If no selection is made, the output type will be determined automatically as the shortest type required to hold all the values in the array. Currently, integers are always signed (no BSCALE/BZERO), so for instance the largest value that can be recorded in 8 bits is 127.</p> <dl> 
<dt><b>scale=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Optionally gives a weight for each entry contributing to histogram bins. The value of this expression is accumulated, in accordance with the <i>combine</i> parameter, into the bin defined by its coordinates. If no expression is given, the value 1 is assumed.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

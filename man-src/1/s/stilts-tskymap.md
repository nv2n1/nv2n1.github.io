---
title: "stilts-tskymap(1)"
name: "stilts-tskymap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-tskymap/"
description: "stilts-tskymap – Calculates sky density maps"
---

<p>stilts-tskymap – Calculates sky density maps</p> <h2>SYNOPSIS</h2>
<pre><code>stilts tskymap [ifmt=&lt;in-format&gt;] [istream=true|false] [in=&lt;table&gt;] [icmd=&lt;cmds&gt;] [ocmd=&lt;cmds&gt;] [omode=out|meta|stats|count|checksum|cgi|discard|topcat|samp|tosql|gui] [out=&lt;out-table&gt;] [ofmt=&lt;out-format&gt;] [lon=&lt;expr/deg&gt;] [lat=&lt;expr/deg&gt;] [tiling=hpx&lt;K&gt;|healpixnest&lt;K&gt;|healpixring&lt;K&gt;|htm&lt;K&gt;] [count=true|false] [cols=&lt;expr&gt;[;&lt;combiner&gt;[;&lt;name&gt;]] ...] [combine=sum|sum-per-unit|count|count-per-unit|mean|median|Q1|Q3|min|max|stdev|stdev_pop|hit] [perunit=steradian|degree2|arcmin2|arcsec2|mas2|uas2] [complete=true|false] [runner=sequential|parallel|parallel&lt;n&gt;|partest]</code></pre><h2>DESCRIPTION</h2>
<p><i>tskymap</i> calculates a weighted density map (or, to put it another way, a histogram) on the sky from columns of an input table. The sky is divided up into some discrete set of tiles according to a specified tessellation scheme (currently HEALPix or HTM are supported), and the required quantities are aggregated into bins corresponding to these tiles. The output table has a column giving the pixel index identifying each tile, plus one or more columns each representing an aggregation of a quantity from the input table.</p>

<p>By default the number of rows from the input table falling within each tile is included as the first column in the output table. But by specifying the <i>cols</i> and <i>combine</i> parameters you can add more columns giving the sum, mean, median or other statistics of input table columns or expressions as well.</p>

<p>The output table can then, for instance, be plotted using <i>plot2sky</i>'s <i>healpix</i> layer type (though an alternative is to do that plot directly using a <i>skydensity</i> layer).</p>

<p>In the case of HEALPix tiling, the result can also be output in a FITS file suitable for use by external applications that understand the semi-standard FITS-Healpix convention. Note in this case, for maximum compatibility, the <i>fits-healpix</i> output format should in general be used.</p>

<p>See also <i>tgridmap</i>, which does the same thing for N-dimensional grid geometry.</p>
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
<dt><b>lon=</b><i>&lt;expr/deg&gt;</i></dt> 

</dl>
<p>Longitude in degrees for the position of each row in the input table. This may simply be a column name, or it may be an algebraic expression as explained in SUN/256. The sky system used here will determine the grid on which the output map is built.</p> <dl> 
<dt><b>lat=</b><i>&lt;expr/deg&gt;</i></dt> 

</dl>
<p>Latitude in degrees for the position of each row in the input table. This may simply be a column name, or it may be an algebraic expression as explained in SUN/256. The sky system used here will determine the grid on which the output map is built.</p> <dl> 
<dt><b>tiling=</b><i>hpx&lt;K&gt;|healpixnest&lt;K&gt;|healpixring&lt;K&gt;|htm&lt;K&gt;</i></dt> 

</dl>
<p>Describes the sky tiling scheme that is in use. One of the following values may be used:</p>

<ul> <li><i>hpxK</i>: alias for <i>healpixnestK</i></li> <li><i>healpixnestK</i>: HEALPix using the Nest scheme at order <i>K</i></li> <li><i>healpixringK</i>: HEALPix using the Ring scheme at order <i>K</i></li> <li><i>htmK</i>: Hierarchical Triangular Mesh at level <i>K</i></li>
</ul>
<p><br/> So for instance <i>hpx5</i> or <i>healpixnest5</i> would both indicate the HEALPix NEST tiling scheme at order 5.</p><p>At level K, there are 12*4^K HEALPix pixels, or 8*4^K HTM pixels on the sky. More information about these tiling schemes can be found at the HEALPix and HTM web sites.</p>
 <dl> 
<dt><b>count=</b><i>true|false</i></dt> 

</dl>
<p>Controls whether a COUNT column is added to the output table along with any other columns that may have been requested. If included, this reports the number of rows from the input table that fell within the corresponding bin.</p> <dl> 
<dt><b>cols=</b><i>&lt;expr&gt;[;&lt;combiner&gt;[;&lt;name&gt;]] ...</i></dt> 

</dl>
<p>Defines the quantities to be calculated. The value is a space-separated list of items, one for each aggregated column in the output table.</p><p>Each item is composed of one, two or three tokens, separated by semicolon (&quot;<i>;</i>&quot;) characters:</p> 
<ul> <li><i>&lt;expr&gt;</i>: (required) column name or expression using the expression language for the quantity to be aggregated.</li> <li><i>&lt;combiner&gt;</i>: (optional) combination method, using the same options as for the <i>combine</i> parameter. If omitted, the value specified for that parameter will be used.</li> <li><i>&lt;name&gt;</i>: (optional) name of output column; if omitted, the <i>&lt;expr&gt;</i> value (perhaps somewhat sanitised) will be used.</li>
</ul>
<p><br/> It is often sufficient just to supply a space-separated list of input table column names for this parameter, but the additional syntax may be required for instance if it's required to calculate both a sum and mean of the same input column.</p> <dl> 
<dt><b>combine=</b><i>sum|sum-per-unit|count|count-per-unit|mean|median|Q1|Q3|min|max|stdev|stdev_pop|hit</i></dt> 

</dl>
<p>Defines the default way that values contributing to the same density map bin are combined together to produce the value assigned to that bin. Possible values are:</p>

<ul> <li><i>sum</i>: the sum of all the combined values per bin</li> <li><i>sum-per-unit</i>: the sum of all the combined values per unit of bin size</li> <li><i>count</i>: the number of non-blank values per bin (weight is ignored)</li> <li><i>count-per-unit</i>: the number of non-blank values per unit of bin size (weight is ignored)</li> <li><i>mean</i>: the mean of the combined values</li> <li><i>median</i>: the median</li> <li><i>Q1</i>: first quartile</li> <li><i>Q3</i>: third quartile</li> <li><i>min</i>: the minimum of all the combined values</li> <li><i>max</i>: the maximum of all the combined values</li> <li><i>stdev</i>: the sample standard deviation of the combined values</li> <li><i>stdev_pop</i>: the population standard deviation of the combined values</li> <li><i>hit</i>: 1 if any values present, NaN otherwise (weight is ignored)</li> <li><i>Q.nnn</i>: quantile nnn (e.g. Q.05 is the fifth percentile)</li>
</ul> 
<p>For density-like values (<i>count-per-unit</i>, <i>sum-per-unit</i>) the scaling is additionally influenced by the <i>perunit</i> parameter.</p>
<p>Note this value may be overridden on a per-column basis by the <i>cols</i> parameter.</p>
 <dl> 
<dt><b>perunit=</b><i>steradian|degree2|arcmin2|arcsec2|mas2|uas2</i></dt> 

</dl>
<p>Defines the unit of sky area used for scaling density-like combinations (e.g. <i>combine</i>=<i>count-per-unit</i> or <i>sum-per-unit</i>). If the combination mode is calculating values per unit area this configures the area scale in question. For non-density-like combination modes (e.g. <i>combine</i>=<i>sum</i> or <i>mean</i>) it has no effect.</p><p>Possible values are:</p> 
<ul> <li><i>steradian</i>: steradian</li> <li><i>degree2</i>: square degree</li> <li><i>arcmin2</i>: square arcminute</li> <li><i>arcsec2</i>: square arcsecond</li> <li><i>mas2</i>: square milliarcsec</li> <li><i>uas2</i>: square microarcsec</li>
</ul> 
 <dl> 
<dt><b>complete=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether the output table contains a row for every pixel in the tiling, or only the rows for pixels in which some of the input data fell.</p><p>The value of this parameter may affect performance as well as output. If you know that most pixels on the sky will be covered, it's probably a good idea to set this true, and if you know that only a small patch of sky will be covered, it's better to set it false.</p>
 <dl> 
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

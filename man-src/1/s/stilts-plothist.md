---
title: "stilts-plothist(1)"
name: "stilts-plothist"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-plothist/"
description: "stilts-plothist – Old-style Histogram"
---

<p>stilts-plothist – Old-style Histogram</p> <h2>SYNOPSIS</h2>
<pre><code>stilts plothist [xpix=&lt;int-value&gt;] [ypix=&lt;int-value&gt;] [font=dialog|serif|...] [fontsize=&lt;int-value&gt;] [fontstyle=plain|bold|italic|bold-italic] [legend=true|false] [title=&lt;value&gt;] [omode=swing|out|cgi|discard|auto] [out=&lt;out-file&gt;] [ofmt=png|png-transp|gif|jpeg|pdf|svg|eps|eps-gzip] [inN=&lt;table&gt;] [ifmtN=&lt;in-format&gt;] [istreamN=true|false] [cmdN=&lt;cmds&gt;] [xdataN=&lt;expr&gt;] [xlo=&lt;float-value&gt;] [xhi=&lt;float-value&gt;] [xlog=true|false] [xflip=true|false] [xlabel=&lt;value&gt;] [subsetNS=&lt;expr&gt;] [nameNS=&lt;value&gt;] [colourNS=&lt;rrggbb&gt;|red|blue|...] [barstyleNS=fill|open|...] [linewidthNS=&lt;int-value&gt;] [dashNS=dot|dash|...|&lt;a,b,...&gt;] [grid=true|false] [antialias=true|false] [sequence=&lt;suffix&gt;,&lt;suffix&gt;,...] [ylo=&lt;float-value&gt;] [yhi=&lt;float-value&gt;] [ylog=true|false] [ylabel=&lt;value&gt;] [weightN=&lt;value&gt;] [binwidth=&lt;float-value&gt;] [norm=true|false] [cumulative=true|false] [binbase=&lt;float-value&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This section describes a deprecated command. It still works, but you are advised to use the more capable <i>plot2plane</i> instead.</p>

<p><i>plothist</i> performs histogram plots, sending the output to a graphical display or writing it to a file in some vector or bitmapped graphics format. You need to supply it with values for one or more sets of X values, in terms of table columns, and it will bin the data and draw bars appropriately. Plot bounds, bin widths etc may be supplied expliicitly, but will be calculated from the data and set from defaults as appropriate otherwise. There are many options available to configure the detailed appearance of the plot, but in its simplest form invocation is quite straightforward. See SUN/256 for more discussion on use of the plotting commands.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>xpix=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>The width of the output graphic in pixels.</p> <dl> 
<dt><b>ypix=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>The height of the output graphic in pixels.</p> <dl> 
<dt><b>font=</b><i>dialog|serif|...</i></dt> 

</dl>
<p>Determines the font that will be used for textual annotation of the plot, including axes etc. At least the following fonts will be available:</p>

<ul> <li><i>serif</i></li> <li><i>sansserif</i></li> <li><i>monospaced</i></li> <li><i>dialog</i></li> <li><i>dialoginput</i></li>
</ul>
<p><br/> as well as a range of system-dependent fonts, possibly including</p>

<ul> <li><i>dejavu_sans</i></li> <li><i>dejavu_sans_mono</i></li> <li><i>dejavu_serif</i></li>
</ul> 
 <dl> 
<dt><b>fontsize=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Sets the font size used for plot annotations.</p> <dl> 
<dt><b>fontstyle=</b><i>plain|bold|italic|bold-italic</i></dt> 

</dl>
<p>Gives a style in which the font is to be applied for plot annotations. Options are <i>plain</i>, <i>bold</i>, <i>italic</i> and <i>bold-italic</i>.</p> <dl> 
<dt><b>legend=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether a legend showing which plotting style is used for each data set. Defaults to true if there is more than one set, false otherwise.</p> <dl> 
<dt><b>title=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>A one-line title to display at the top of the plot.</p> <dl> 
<dt><b>omode=</b><i>swing|out|cgi|discard|auto</i></dt> 

</dl>
<p>Determines how the drawn plot will be output, see SUN/256.</p>

<ul> <li><i>swing</i>: Plot will be displayed in a window on the screen. This plot is &quot;live&quot;; it can be resized and (except for old-style plots) navigated around with mouse actions in the same way as plots in TOPCAT.</li> <li><i>out</i>: Plot will be written to a file given by <i>out</i> using the graphics format given by <i>ofmt</i>.</li> <li><i>cgi</i>: Plot will be written in a way suitable for CGI use direct from a web server. The output is in the graphics format given by <i>ofmt</i>, preceded by a suitable &quot;Content-type&quot; declaration.</li> <li><i>discard</i>: Plot is drawn, but discarded. There is no output.</li> <li><i>auto</i>: Behaves as <i>swing</i> or <i>out</i> mode depending on presence of <i>out</i> parameter</li>
</ul> 
 <dl> 
<dt><b>out=</b><i>&lt;out-file&gt;</i></dt> 

</dl>
<p>The location of the output file. This is usually a filename to write to. If it is equal to the special value &quot;-&quot; the output will be written to standard output.</p> <dl> 
<dt><b>ofmt=</b><i>png|png-transp|gif|jpeg|pdf|svg|eps|eps-gzip</i></dt> 

</dl>
<p>Graphics format in which the plot is written to the output file, see SUN/256. One of:</p>

<ul> <li><i>png</i>: PNG</li> <li><i>png-transp</i>: PNG with transparent background</li> <li><i>gif</i>: GIF</li> <li><i>jpeg</i>: JPEG</li> <li><i>pdf</i>: Portable Document Format</li> <li><i>svg</i>: Scalable Vector Graphics</li> <li><i>eps</i>: Encapsulated PostScript</li> <li><i>eps-gzip</i>: Gzipped Encapsulated PostScript</li>
</ul>
<p><br/> May default to a sensible value depending on the filename given by <i>out</i>.</p> <dl> 
<dt><b>inN=</b><i>&lt;table&gt;</i></dt> 

</dl>
<p>The location of the input table. This may take one of the following forms:</p>

<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>ifmtN</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>ifmtN=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the input table as specified by parameter <i>inN</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>istreamN=</b><i>true|false</i></dt> 

</dl>
<p>If set true, the input table specified by the <i>inN</i> parameter will be read as a stream. It is necessary to give the <i>ifmtN</i> parameter in this case. Depending on the required operations and processing mode, this may cause the read to fail (sometimes it is necessary to read the table more than once). It is not normally necessary to set this flag; in most cases the data will be streamed automatically if that is the best thing to do. However it can sometimes result in less resource usage when processing large files in certain formats (such as VOTable). This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>cmdN=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the table. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>xdataN=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Gives a column name or expression for the x axis data for table N. The expression is a numeric algebraic expression based on column names as described in SUN/256</p> <dl> 
<dt><b>xlo=</b><i>&lt;float-value&gt;</i></dt> 

</dl>
<p>The lower limit for the plotted x axis. If not set, a value will be chosen which is low enough to accommodate all the data.</p> <dl> 
<dt><b>xhi=</b><i>&lt;float-value&gt;</i></dt> 

</dl>
<p>The upper limit for the plotted x axis. If not set, a value will be chosen which is high enough to accommodate all the data.</p> <dl> 
<dt><b>xlog=</b><i>true|false</i></dt> 

</dl>
<p>If false (the default), the scale on the x axis is linear; if true it is logarithmic.</p> <dl> 
<dt><b>xflip=</b><i>true|false</i></dt> 

</dl>
<p>If set true, the scale on the x axis will increase in the opposite sense from usual (e.g. right to left rather than left to right).</p> <dl> 
<dt><b>xlabel=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Specifies a label to be used for annotating axis x. A default values based on the plotted data will be used if no value is supplied for this parameter.</p> <dl> 
<dt><b>subsetNS=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>Gives the selection criterion for the subset labelled &quot;<i>NS</i>&quot;. This is a boolean expression which may be the name of a boolean-valued column or any other boolean-valued expression. Rows for which the expression evaluates true will be included in the subset, and those for which it evaluates false will not.</p> <dl> 
<dt><b>nameNS=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Provides a name to use for a subset with the symbolic label NS. This name will be used for display in the legend, if one is displayed.</p> <dl> 
<dt><b>colourNS=</b><i>&lt;rrggbb&gt;|red|blue|...</i></dt> 

</dl>
<p>Defines the colour of bars plotted for data set NS. The value may be a 6-digit hexadecimal number giving red, green and blue intensities, e.g. &quot;<i>ff00ff</i>&quot; for magenta. Alternatively it may be the name of one of the pre-defined colours. These are currently red, blue, green, grey, magenta, cyan, orange, pink, yellow, black and white.</p><p>For most purposes, either the American or the British spelling is accepted for this parameter name.</p>
 <dl> 
<dt><b>barstyleNS=</b><i>fill|open|...</i></dt> 

</dl>
<p>Defines how histogram bars will be drawn for dataset NS. The options are:</p>

<ul> <li><i>fill</i></li> <li><i>open</i></li> <li><i>tops</i></li> <li><i>semi</i></li> <li><i>semitops</i></li> <li><i>spikes</i></li> <li><i>fillover</i></li> <li><i>openover</i></li>
</ul> 
 <dl> 
<dt><b>linewidthNS=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Defines the line width for lines drawn as part of the bars for dataset NS. Only certain bar styles are affected by the line width.</p> <dl> 
<dt><b>dashNS=</b><i>dot|dash|...|&lt;a,b,...&gt;</i></dt> 

</dl>
<p>Defines the dashing pattern for lines drawn for dataset NS. To generate a dashed line the value may be one of the named dash types:</p>

<ul> <li><i>dot</i></li> <li><i>dash</i></li> <li><i>longdash</i></li> <li><i>dotdash</i></li>
</ul>
<p><br/> or may be a comma-separated string of on/off length values such as &quot;<i>4,2,8,2</i>&quot;. A <i>null</i> value indicates a solid line. Only certain bar styles are affected by the dash pattern.</p> <dl> 
<dt><b>grid=</b><i>true|false</i></dt> 

</dl>
<p>If true, grid lines are drawn on the plot. If false, they are absent.</p> <dl> 
<dt><b>antialias=</b><i>true|false</i></dt> 

</dl>
<p>Controls whether lines are drawn using antialiasing, where applicable. If lines are drawn to a bitmapped-type graphics output format setting this parameter to true smooths the lines out by using gradations of colour for diagonal lines, and setting it false simply sets each pixel in the line to on or off. For vector-type graphics output formats, or for cases in which no diagonal lines are drawn, the setting of this parameter has no effect. Setting it true may slow the plot down slightly.</p> <dl> 
<dt><b>sequence=</b><i>&lt;suffix&gt;,&lt;suffix&gt;,...</i></dt> 

</dl>
<p>Can be used to control the sequence in which different datasets and subsets are plotted. This will affect which symbols are plotted on top of, and so potentially obscure, which other ones. The value of this parameter is a comma-separated list of the &quot;<i>NS</i>&quot; suffixes which appear on the parameters which apply to subsets. The sets which are named will be plotted in order, so the first-named one will be at the bottom (most likely to be obscured). Note that if this parameter is supplied, then only those sets which are named will be plotted, so this parameter may also be used to restrict which plots appear (though it may not be the most efficient way of doing this). If no explicit value is supplied for this parameter, sets will be plotted in some sequence decided by STILTS (probably alphabetic by suffix).</p> <dl> 
<dt><b>ylo=</b><i>&lt;float-value&gt;</i></dt> 

</dl>
<p>Lower bound for Y axis.</p> <dl> 
<dt><b>yhi=</b><i>&lt;float-value&gt;</i></dt> 

</dl>
<p>Upper bound for Y axis. Autogenerated from the data if not supplied.</p> <dl> 
<dt><b>ylog=</b><i>true|false</i></dt> 

</dl>
<p>Whether to use a logarithmic scale for the Y axis.</p> <dl> 
<dt><b>ylabel=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Specifies a label for annotating the vertical axis. A default value based on the type of histogram will be used if no value is supplied for this parameter.</p> <dl> 
<dt><b>weightN=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Defines a weighting for each point accumulated to determine the height of plotted bars. If this parameter has a value other than 1 (the default) then instead of simply accumulating the number of points per bin to determine bar height, the bar height will be the sum over the weighting expression for the points in each bin. Note that with weighting, the figure drawn is no longer strictly speaking a histogram.</p><p>When weighted, bars can be of negative height. An anomaly of the plot as currently implemented is that the Y axis never descends below zero, so any such bars are currently invisible. This may be amended in a future release (contact the author to lobby for such an amendment).</p>
 <dl> 
<dt><b>binwidth=</b><i>&lt;float-value&gt;</i></dt> 

</dl>
<p>Defines the width on the X axis of histogram bins. If the X axis is logarithmic, then this is a multiplicative value.</p> <dl> 
<dt><b>norm=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether bin counts are normalised. If true, histogram bars are scaled such that summed height of all bars over the whole dataset is equal to one. Otherwise (the default), no scaling is done.</p> <dl> 
<dt><b>cumulative=</b><i>true|false</i></dt> 

</dl>
<p>Determines whether historams are cumulative. When false (the default), the height of each bar is determined by counting the number of points which fall into the range on the X axis that it covers. When true, the height is determined by counting all the points between negative infinity and the upper bound of the range on the X axis that it covers.</p> <dl> 
<dt><b>binbase=</b><i>&lt;float-value&gt;</i></dt> 

</dl>
<p>Adjusts the offset of the bins. By default zero (or one for logarithmic X axis) is a boundary between bins; other boundaries are defined by this and the bin width. If this value is adjusted, the lower bound of one of the bins will be set to this value, so all the bins move along by the corresponding distance.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

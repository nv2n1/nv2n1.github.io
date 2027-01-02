---
title: "stilts-plot2cube(1)"
name: "stilts-plot2cube"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-plot2cube/"
description: "stilts-plot2cube – Draws a cube plot"
---

<p>stilts-plot2cube – Draws a cube plot</p> <h2>SYNOPSIS</h2>
<pre><code>stilts plot2cube [xpix=&lt;int-value&gt;] [ypix=&lt;int-value&gt;] [insets=&lt;top&gt;,&lt;left&gt;,&lt;bottom&gt;,&lt;right&gt;] [omode=swing|out|cgi|discard|auto] [storage=simple|memory|disk|policy|cache|basic-cache|persistent|parallel] [seq=&lt;suffix&gt;[,...]] [legend=true|false|null] [legborder=true|false] [legopaque=true|false] [legseq=&lt;suffix&gt;[,...]] [legpos=&lt;xfrac,yfrac&gt;] [title=&lt;value&gt;] [auxmap=&lt;map-name&gt;|&lt;color&gt;-&lt;color&gt;[-&lt;color&gt;...]] [auxclip=&lt;lo&gt;,&lt;hi&gt;] [auxflip=true|false] [auxquant=&lt;number&gt;] [auxfunc=log|linear|histogram|...] [auxmin=&lt;number&gt;] [auxmax=&lt;number&gt;] [auxlabel=&lt;text&gt;] [auxcrowd=&lt;factor&gt;] [auxwidth=&lt;pixels&gt;] [auxvisible=true|false|null] [forcebitmap=true|false] [compositor=0..1] [animate=&lt;table&gt;] [afmt=&lt;in-format&gt;] [astream=true|false] [acmd=&lt;cmds&gt;] [parallel=&lt;int-value&gt;] [xscale=linear|log|asinh(&lt;a&gt;)|symlog(&lt;t&gt;,&lt;s&gt;)] [yscale=linear|log|asinh(&lt;a&gt;)|symlog(&lt;t&gt;,&lt;s&gt;)] [zscale=linear|log|asinh(&lt;a&gt;)|symlog(&lt;t&gt;,&lt;s&gt;)] [xlog=true|false] [ylog=true|false] [zlog=true|false] [xflip=true|false] [yflip=true|false] [zflip=true|false] [isometric=true|false] [xlabel=&lt;text&gt;] [ylabel=&lt;text&gt;] [zlabel=&lt;text&gt;] [xcrowd=&lt;number&gt;] [ycrowd=&lt;number&gt;] [zcrowd=&lt;number&gt;] [labelangle=horizontal|angled|adaptive] [frame=true|false] [minor=true|false] [gridaa=true|false] [texttype=plain|antialias|latex] [fontsize=&lt;int-value&gt;] [fontstyle=standard|serif|mono] [fontweight=plain|bold|italic|bold_italic] [xmin=&lt;number&gt;] [xmax=&lt;number&gt;] [xsub=&lt;lo&gt;,&lt;hi&gt;] [ymin=&lt;number&gt;] [ymax=&lt;number&gt;] [ysub=&lt;lo&gt;,&lt;hi&gt;] [zmin=&lt;number&gt;] [zmax=&lt;number&gt;] [zsub=&lt;lo&gt;,&lt;hi&gt;] [phi=&lt;degrees&gt;] [theta=&lt;degrees&gt;] [psi=&lt;degrees&gt;] [zoom=&lt;factor&gt;] [xoff=&lt;pixels&gt;] [yoff=&lt;pixels&gt;] [zoomaxes=[[x][y][z]]] [zoomfactor=&lt;number&gt;] [leglabelN=&lt;text&gt;] [layerN=&lt;layer-type&gt; &lt;layerN-specific-params&gt;] [geomN=components|vector|polar]</code></pre><h2>DESCRIPTION</h2>
<p><i>plot2cube</i> draws plots in a Cartesian 3-dimensional space. The plotting volume is a cube, which is viewed from the outside and usually bounded by an annotated wire frame.</p>

<p>Positional coordinates are by default specified as <i>x</i>, <i>y</i>, <i>z</i> triples, e.g.: plot2cube layer1=mark in1=sim.fits x1=XPOS y1=YPOS z1=ZPOS However other coordinate specifications can be chosen using the per-layer <i>geomN</i> parameter, e.g.: plot2cube layer1=mark in=sim.fits geom1=vector xyz1=POS3D or plot2cube layer1=mark in1=sphere.fits geom1=polar lon1=RA lat1=DEC r1=RADIUS</p>

<p>Content is added to the plot by specifying one or more plot layers using the <i>layerN</i> parameter. The <i>N</i> part is a suffix applied to all the parameters affecting a given layer; any suffix (including the empty string) may be used. Available layers for this plot type are: <i>mark</i>, <i>size</i>, <i>sizexy</i>, <i>xyzvector</i>, <i>xyzerror</i>, <i>link2</i>, <i>mark2</i>, <i>poly4</i>, <i>mark4</i>, <i>polygon</i>, <i>label</i>, <i>line3d</i>, <i>contour</i>, <i>spheregrid</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>xpix=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Size of the output image in the X direction in pixels. This includes space for any axis labels, padding and other decoration outside the plot area itself. See also <i>insets</i>.</p> <dl> 
<dt><b>ypix=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Size of the output image in the Y direction in pixels. This includes space for any axis labels, padding and other decoration outside the plot area itself. See also <i>insets</i>.</p> <dl> 
<dt><b>insets=</b><i>&lt;top&gt;,&lt;left&gt;,&lt;bottom&gt;,&lt;right&gt;</i></dt> 

</dl>
<p>Defines the amount of space in pixels around the actual plotting area. This space is used for axis labels, and other decorations and any left over forms an empty border.</p><p>The size and position of the actual plotting area is determined by this parameter along with <i>xpix</i> and <i>ypix</i>.</p>
<p>The value of this parameter is 4 comma separated integers: <i>&lt;top&gt;,&lt;left&gt;,&lt;bottom&gt;,&lt;right&gt;</i>. Any or all of these values may be left blank, in which case the corresponding margin will be calculated automatically according to how much space is required.</p>
 <dl> 
<dt><b>omode=</b><i>swing|out|cgi|discard|auto</i></dt> 

</dl>
<p>Determines how the drawn plot will be output, see SUN/256.</p>

<ul> <li><i>swing</i>: Plot will be displayed in a window on the screen. This plot is &quot;live&quot;; it can be resized and (except for old-style plots) navigated around with mouse actions in the same way as plots in TOPCAT.</li> <li><i>out</i>: Plot will be written to a file given by <i>out</i> using the graphics format given by <i>ofmt</i>.</li> <li><i>cgi</i>: Plot will be written in a way suitable for CGI use direct from a web server. The output is in the graphics format given by <i>ofmt</i>, preceded by a suitable &quot;Content-type&quot; declaration.</li> <li><i>discard</i>: Plot is drawn, but discarded. There is no output.</li> <li><i>auto</i>: Behaves as <i>swing</i> or <i>out</i> mode depending on presence of <i>out</i> parameter</li>
</ul> 
 <dl> 
<dt><b>storage=</b><i>simple|memory|disk|policy|cache|basic-cache|persistent|parallel</i></dt> 

</dl>
<p>Determines the way that data is accessed when constructing the plot. There are two main options, cached or not. If no caching is used then rows are read sequentially from the specified input table(s) every time they are required. This generally requires a small resource footprint (though that can depend on how the table is specified) and makes sense if the data only needs to be scanned once or perhaps if the table is very large. If caching is used then the required data is read once from the specified input table(s), then prepared and cached before any plotting is performed, and plots are done using this cached data. This may use a significant amount of storage for large tables but it's usually more sensible (faster) if the data will need to be scanned multiple times. There are various options for cache storage.</p><p>The options are:</p> 
<ul> <li><i>simple</i>: no caching, data read directly from input table</li> <li><i>memory</i>: cached to memory; OutOfMemoryError possible for very large plots</li> <li><i>disk</i>: cached to disk</li> <li><i>policy</i>: cached using application-wide default storage policy, which is usually adaptive (memory/disk hybrid)</li> <li><i>persistent</i>: cached to persistent files on disk, in the system temporary directory (defined by system property <i>java.io.tmpdir</i>). If this is used, plot data will be stored on disk in a way that means they can be re-used between STILTS invocations, so data preparation can be avoided on subsequent runs. Note however it can leave potentially large files in your temporary directory.</li> <li><i>cache</i>: synonym for <i>memory</i> (backward compatibility)</li> <li><i>basic-cache</i>: dumber version of <i>memory</i> (no optimisation for constant-valued columns)</li> <li><i>parallel</i>: experimental version of memory-based cache that reads into the cache in parallel for large files. This will make the plot faster to prepare, but interaction is a bit slower and sequence-dependent attributes of the plot may not come out right. This experimental option may be withdrawn or modified in future releases.</li>
</ul> 
<p>The default value is <i>memory</i> if a live plot is being generated (<i>omode=swing</i>), since in that case the plot needs to be redrawn every time the user performs plot navigation actions or resizes the window, or if animations are being produced. Otherwise (e.g. output to a graphics file) the default is <i>simple</i>.</p>
 <dl> 
<dt><b>seq=</b><i>&lt;suffix&gt;[,...]</i></dt> 

</dl>
<p>Contains a comma-separated list of layer suffixes to determine the order in which layers are drawn on the plot. This can affect which symbol are plotted on top of, and so potentially obscure, which other ones.</p><p>When specifying a plot, multiple layers may be specified, each introduced by a parameter <i>layer&lt;N&gt;</i>, where <i>&lt;N&gt;</i> is a different (arbitrary) suffix labelling the layer, and is appended to all the parameters specific to defining that layer.</p>
<p>By default the layers are drawn on the plot in the order in which the <i>layer*</i> parameters appear on the command line. However if this parameter is specified, each comma-separated element is interpreted as a layer suffix, giving the ordered list of layers to plot. Every element of the list must be a suffix with a corresponding <i>layer</i> parameter, but missing or repeated elements are allowed.</p>
 <dl> 
<dt><b>legend=</b><i>true|false|null</i></dt> 

</dl>
<p>Whether to draw a legend or not. If no value is supplied, the decision is made automatically: a legend is drawn only if it would have more than one entry.</p> <dl> 
<dt><b>legborder=</b><i>true|false</i></dt> 

</dl>
<p>If true, a line border is drawn around the legend.</p> <dl> 
<dt><b>legopaque=</b><i>true|false</i></dt> 

</dl>
<p>If true, the background of the legend is opaque, and the legend obscures any plot components behind it. Otherwise, it's transparent.</p> <dl> 
<dt><b>legseq=</b><i>&lt;suffix&gt;[,...]</i></dt> 

</dl>
<p>Determines which layers are represented in the legend (if present) and in which order they appear. The legend has a line for each layer label (as determined by the <i>leglabelN</i> parameter). If multiple layers have the same label, they will contribute to the same entry in the legend, with style icons plotted over each other. The value of this parameter is a comma-separated sequence of layer suffixes, which determines the order in which the legend entries appear. Layers with suffixes missing from this list do not show up in the legend at all.</p><p>If no value is supplied (the default), the sequence is the same as the layer plotting sequence (see <i>seq</i>).</p>
 <dl> 
<dt><b>legpos=</b><i>&lt;xfrac,yfrac&gt;</i></dt> 

</dl>
<p>Determines the internal position of the legend on the plot. The value is a comma-separated pair of values giving the X and Y positions of the legend within the plotting bounds, so for instance &quot;<i>0.5,0.5</i>&quot; will put the legend right in the middle of the plot. If no value is supplied, the legend will appear outside the plot boundary.</p> <dl> 
<dt><b>title=</b><i>&lt;value&gt;</i></dt> 

</dl>
<p>Text of a title to be displayed at the top of the plot. If null, the default, no title is shown and there's more space for the graphics.</p> <dl> 
<dt><b>auxmap=</b><i>&lt;map-name&gt;|&lt;color&gt;-&lt;color&gt;[-&lt;color&gt;...]</i></dt> 

</dl>
<p>Color map used for Aux axis shading.</p><p>A mixed bag of colour ramps are available as listed in SUN/256: <i>inferno</i>, <i>magma</i>, <i>plasma</i>, <i>viridis</i>, <i>cividis</i>, <i>cubehelix</i>, <i>sron</i>, <i>rainbow</i>, <i>rainbow2</i>, <i>rainbow3</i>, <i>pastel</i>, <i>cosmic</i>, <i>ember</i>, <i>gothic</i>, <i>rainforest</i>, <i>voltage</i>, <i>bubblegum</i>, <i>gem</i>, <i>chroma</i>, <i>sunset</i>, <i>neon</i>, <i>tropical</i>, <i>accent</i>, <i>gnuplot</i>, <i>gnuplot2</i>, <i>specxby</i>, <i>set1</i>, <i>paired</i>, <i>hotcold</i>, <i>guppy</i>, <i>iceburn</i>, <i>redshift</i>, <i>pride</i>, <i>rdbu</i>, <i>piyg</i>, <i>brbg</i>, <i>cyan-magenta</i>, <i>red-blue</i>, <i>brg</i>, <i>heat</i>, <i>cold</i>, <i>light</i>, <i>greyscale</i>, <i>colour</i>, <i>standard</i>, <i>bugn</i>, <i>bupu</i>, <i>orrd</i>, <i>pubu</i>, <i>purd</i>, <i>painbow</i>, <i>huecl</i>, <i>infinity</i>, <i>hue</i>, <i>intensity</i>, <i>rgb_red</i>, <i>rgb_green</i>, <i>rgb_blue</i>, <i>hsv_h</i>, <i>hsv_s</i>, <i>hsv_v</i>, <i>yuv_y</i>, <i>yuv_u</i>, <i>yuv_v</i>, <i>scale_hsv_s</i>, <i>scale_hsv_v</i>, <i>scale_yuv_y</i>, <i>mask</i>, <i>blacker</i>, <i>whiter</i>, <i>transparency</i>. Note: many of these, including rainbow-like ones, are frowned upon by the visualisation community.</p>
<p>You can also construct your own custom colour map by giving a sequence of colour names separated by minus sign (&quot;<i>-</i>&quot;) characters. In this case the ramp is a linear interpolation between each pair of colours named, using the same syntax as when specifying a colour value. So for instance &quot;<i>yellow-hotpink-#0000ff</i>&quot; would shade from yellow via hot pink to blue.</p>
 <dl> 
<dt><b>auxclip=</b><i>&lt;lo&gt;,&lt;hi&gt;</i></dt> 

</dl>
<p>Defines a subrange of the colour ramp to be used for Aux shading. The value is specified as a (low,high) comma-separated pair of two numbers between 0 and 1.</p><p>If the full range <i>0,1</i> is used, the whole range of colours specified by the selected shader will be used. But if for instance a value of <i>0,0.5</i> is given, only those colours at the left hand end of the ramp will be seen.</p>
<p>If the null (default) value is chosen, a default clip will be used. This generally covers most or all of the range 0-1 but for colour maps which fade to white, a small proportion of the lower end may be excluded, to ensure that all the colours are visually distinguishable from a white background. This default is usually a good idea if the colour map is being used with something like a scatter plot, where markers are plotted against a white background. However, for something like a density map when the whole plotting area is tiled with colours from the map, it may be better to supply the whole range <i>0,1</i> explicitly.</p>
 <dl> 
<dt><b>auxflip=</b><i>true|false</i></dt> 

</dl>
<p>If true, the colour map on the Aux axis will be reversed.</p> <dl> 
<dt><b>auxquant=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Allows the colour map used for the Aux axis to be quantised. If an integer value N is chosen then the colour map will be viewed as N discrete evenly-spaced levels, so that only N different colours will appear in the plot. This can be used to generate a contour-like effect, and may make it easier to trace the boundaries of regions of interest by eye.</p><p>If left blank, the colour map is nominally continuous (though in practice it may be quantised to a medium-sized number like 256).</p>
 <dl> 
<dt><b>auxfunc=</b><i>log|linear|histogram|...</i></dt> 

</dl>
<p>Defines the way that values in the Aux range are mapped to the selected colour ramp.</p><p>The available options are:</p> 
<ul> <li><i>log</i>: Logarithmic scaling, positive values only</li> <li><i>linear</i>: Linear scaling</li> <li><i>histogram</i>: Scaling follows data distribution, with linear axis</li> <li><i>histolog</i>: Scaling follows data distribution, with logarithmic axis, positive values only</li> <li><i>asinh</i>: Asinh scaling, wide dynamic range for both positive and negative values</li> <li><i>sqrt</i>: Square root scaling</li> <li><i>square</i>: Square scaling</li> <li><i>acos</i>: Inverse cosine Scaling</li> <li><i>cos</i>: Cosine Scaling</li>
</ul> 
<p>For all these options, the full range of valid data values is used, and displayed on the colour bar if applicable. Note that logarithmic-based options <i>Log</i> and <i>HistoLog</i> will ignore non-positive values. The <i>Linear</i>, <i>Log</i>, <i>Square</i> and <i>Sqrt</i> options just apply the named function to the full data range. The histogram options on the other hand use a scaling function that corresponds to the actual distribution of the data, so that there are about the same number of points (or pixels, or whatever is being scaled) of each colour. The histogram options are somewhat more expensive, but can be a good choice if you are exploring data whose distribution is unknown or not well-behaved over its min-max range. The <i>Histogram</i> and <i>HistoLog</i> options both assign the colours in the same way, but they display the colour ramp with linear or logarithmic annotation respectively; the <i>HistoLog</i> option also ignores non-positive values.</p>
 <dl> 
<dt><b>auxmin=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Minimum value of the data coordinate on the Aux axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>auxmax=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Maximum value of the data coordinate on the Aux axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>auxlabel=</b><i>&lt;text&gt;</i></dt> 

</dl>
<p>Sets the label used to annotate the aux axis, if it is visible.</p> <dl> 
<dt><b>auxcrowd=</b><i>&lt;factor&gt;</i></dt> 

</dl>
<p>Determines how closely the tick marks are spaced on the Aux axis, if visible. The default value is 1, meaning normal crowding. Larger values result in more ticks, and smaller values fewer ticks. Tick marks will not however be spaced so closely that the labels overlap each other, so to get very closely spaced marks you may need to reduce the font size as well.</p> <dl> 
<dt><b>auxwidth=</b><i>&lt;pixels&gt;</i></dt> 

</dl>
<p>Determines the lateral size of the aux colour ramp, if visible, in pixels.</p> <dl> 
<dt><b>auxvisible=</b><i>true|false|null</i></dt> 

</dl>
<p>Determines whether the aux axis colour ramp is displayed alongside the plot.</p><p>If not supplied (the default), the aux axis will be visible when aux shading is used in any of the plotted layers.</p>
 <dl> 
<dt><b>forcebitmap=</b><i>true|false</i></dt> 

</dl>
<p>Affects whether rendering of the data contents of a plot (though not axis labels etc) is always done to an intermediate bitmap rather than, where possible, being painted using graphics primitives. This is a rather arcane setting that may nevertheless have noticeable effects on the appearance and size of an output graphics file, as well as plotting time. For some types of plot (e.g. <i>shadingN=auto</i> or <i>shadingN=density</i>) it will have no effect, since this kind of rendering happens in any case.</p><p>When writing to vector graphics formats (PDF and PostScript), setting it true will force the data contents to be bitmapped. This may make the output less beautiful (round markers will no longer be perfectly round), but it may result in a much smaller file if there are very many data points.</p>
<p>When writing to bitmapped output formats (PNG, GIF, JPEG, ...), it fixes shapes to be the same as seen on the screen rather than be rendered at the mercy of the graphics system, which sometimes introduces small distortions.</p>
 <dl> 
<dt><b>compositor=</b><i>0..1</i></dt> 

</dl>
<p>Defines how multiple overplotted partially transparent pixels are combined to form a resulting colour. The way this is used depends on the details of the specified plot.</p><p>Currently, this parameter takes a &quot;boost&quot; value in the range 0..1. If the value is zero, saturation semantics are used: RGB colours are added in proporition to their associated alpha value until the total alpha is saturated (reaches 1), after which additional pixels have no further effect. For larger boost values, the effect is similar, but any non-zero alpha in the output is boosted to the given minimum value. The effect of this is that even very slightly populated pixels can be visually distinguished from unpopulated ones which may not be the case for saturation composition.</p>
 <dl> 
<dt><b>animate=</b><i>&lt;table&gt;</i></dt> 

</dl>
<p>If not null, this parameter causes the command to create a sequence of plots instead of just one. The parameter value is a table with one row for each frame to be produced. Columns in the table are interpreted as parameters which may take different values for each frame; the column name is the parameter name, and the value for a given frame is its value from that row. Animating like this is considerably more efficient than invoking the STILTS command in a loop.</p><p>The location of the animation control table. This may take one of the following forms:</p> 
<ul> <li>A filename.</li> <li>A URL.</li> <li>The special value &quot;<i>-</i>&quot;, meaning standard input. In this case the input format must be given explicitly using the <i>afmt</i> parameter. Note that not all formats can be streamed in this way.</li> <li>A scheme specification of the form <i>:&lt;scheme-name&gt;:&lt;scheme-args&gt;</i>.</li> <li>A system command line with either a &quot;<i>&lt;</i>&quot; character at the start, or a &quot;<i>|</i>&quot; character at the end (&quot;<i>&lt;syscmd</i>&quot; or &quot;<i>syscmd|</i>&quot;). This executes the given pipeline and reads from its standard output. This will probably only work on unix-like systems.</li>
</ul>
<p><br/> In any case, compressed data in one of the supported compression formats (gzip, Unix compress or bzip2) will be decompressed transparently.</p> <dl> 
<dt><b>afmt=</b><i>&lt;in-format&gt;</i></dt> 

</dl>
<p>Specifies the format of the animation control table as specified by parameter <i>animate</i>. The known formats are listed in SUN/256. This flag can be used if you know what format your table is in. If it has the special value <i>(auto)</i> (the default), then an attempt will be made to detect the format of the table automatically. This cannot always be done correctly however, in which case the program will exit with an error explaining which formats were attempted. This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>astream=</b><i>true|false</i></dt> 

</dl>
<p>If set true, the animation control table specified by the <i>animate</i> parameter will be read as a stream. It is necessary to give the <i>afmt</i> parameter in this case. Depending on the required operations and processing mode, this may cause the read to fail (sometimes it is necessary to read the table more than once). It is not normally necessary to set this flag; in most cases the data will be streamed automatically if that is the best thing to do. However it can sometimes result in less resource usage when processing large files in certain formats (such as VOTable). This parameter is ignored for scheme-specified tables.</p> <dl> 
<dt><b>acmd=</b><i>&lt;cmds&gt;</i></dt> 

</dl>
<p>Specifies processing to be performed on the animation control table as specified by parameter <i>animate</i>, before any other processing has taken place. The value of this parameter is one or more of the filter commands described in SUN/256. If more than one is given, they must be separated by semicolon characters (&quot;;&quot;). This parameter can be repeated multiple times on the same command line to build up a list of processing steps. The sequence of commands given in this way defines the processing pipeline which is performed on the table.</p><p>Commands may alternatively be supplied in an external file, by using the indirection character '<i>@</i>'. Thus a value of &quot;<i>@filename</i>&quot; causes the file <i>filename</i> to be read for a list of filter commands to execute. The commands in the file may be separated by newline characters and/or semicolons, and lines which are blank or which start with a '<i>#</i>' character are ignored. A backslash character '<i>\fR' at the end of a line joins it with the following line.</i></p>
 <dl> 
<dt><b>parallel=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Determines how many threads will run in parallel if animation output is being produced. Only used if the <i>animate</i> parameter is supplied. The default value is the number of processors apparently available to the JVM.</p> <dl> 
<dt><b>xscale=</b><i>linear|log|asinh(&lt;a&gt;)|symlog(&lt;t&gt;,&lt;s&gt;)</i></dt> 

</dl>
<p>Defines the mapping of data to graphical coordinates on the X axis. Options are:</p>

<ul> <li><i>linear</i>: Linear scale</li> <li><i>log</i>: Logarithmic scale</li> <li><i>asinh</i>: Scaling based on inverse hyperbolic sin function. This is approximately linear near the origin, and approximately logarithmic far from it. It has one parameter, the &quot;linear width&quot; <i>a</i>, which controls the extent of the linear-like region, and must be strictly positive. The function is <i>x-&gt;asinh(x/a)</i>.</li> <li><i>symlog</i>: Symmetric logarithmic scale. This is linear near the origin, and positive/negative logarithmic for larger values. It has two parameters, <i>t</i> (a.k.a. <i>linthresh</i>) and <i>s</i> (a.k.a. <i>linscale</i>). Both parameters must be strictly positive. The linear region is in the range <i>-t&lt;x&lt;+t</i>, and the graphical extent of the region from the origin to <i>t</i> is the same as <i>s</i> decades in the logarithmic region.</li>
</ul> 
<p>For those options which have parameters, the values are specified after the name in brackets, e.g. &quot;<i>symlog(10,0.5)</i>&quot;. If the parameters are missing (e.g. &quot;<i>symlog</i>&quot;) some default values are used.</p>
<p>The <i>linear</i> and <i>log</i> options should be self-explanatory. <i>symlog</i> and <i>asinh</i> allow plots over a wide dynamic range like <i>log</i>, but unlike <i>log</i> they can accommodate negative as well as positive values. In both cases scaling near the origin is more or less linear (like x), and scaling far from the origin is more or less logarithmic, (like (log(x) or -log(-x)). The <i>symlog</i> option simply switches between the two regimes at a given threshold, while <i>asinh</i> transitions smoothly. These options were copied from the equivalent functionality in matplotlib.</p>
 <dl> 
<dt><b>yscale=</b><i>linear|log|asinh(&lt;a&gt;)|symlog(&lt;t&gt;,&lt;s&gt;)</i></dt> 

</dl>
<p>Defines the mapping of data to graphical coordinates on the Y axis. Options are:</p>

<ul> <li><i>linear</i>: Linear scale</li> <li><i>log</i>: Logarithmic scale</li> <li><i>asinh</i>: Scaling based on inverse hyperbolic sin function. This is approximately linear near the origin, and approximately logarithmic far from it. It has one parameter, the &quot;linear width&quot; <i>a</i>, which controls the extent of the linear-like region, and must be strictly positive. The function is <i>x-&gt;asinh(x/a)</i>.</li> <li><i>symlog</i>: Symmetric logarithmic scale. This is linear near the origin, and positive/negative logarithmic for larger values. It has two parameters, <i>t</i> (a.k.a. <i>linthresh</i>) and <i>s</i> (a.k.a. <i>linscale</i>). Both parameters must be strictly positive. The linear region is in the range <i>-t&lt;x&lt;+t</i>, and the graphical extent of the region from the origin to <i>t</i> is the same as <i>s</i> decades in the logarithmic region.</li>
</ul> 
<p>For those options which have parameters, the values are specified after the name in brackets, e.g. &quot;<i>symlog(10,0.5)</i>&quot;. If the parameters are missing (e.g. &quot;<i>symlog</i>&quot;) some default values are used.</p>
<p>The <i>linear</i> and <i>log</i> options should be self-explanatory. <i>symlog</i> and <i>asinh</i> allow plots over a wide dynamic range like <i>log</i>, but unlike <i>log</i> they can accommodate negative as well as positive values. In both cases scaling near the origin is more or less linear (like x), and scaling far from the origin is more or less logarithmic, (like (log(x) or -log(-x)). The <i>symlog</i> option simply switches between the two regimes at a given threshold, while <i>asinh</i> transitions smoothly. These options were copied from the equivalent functionality in matplotlib.</p>
 <dl> 
<dt><b>zscale=</b><i>linear|log|asinh(&lt;a&gt;)|symlog(&lt;t&gt;,&lt;s&gt;)</i></dt> 

</dl>
<p>Defines the mapping of data to graphical coordinates on the Z axis. Options are:</p>

<ul> <li><i>linear</i>: Linear scale</li> <li><i>log</i>: Logarithmic scale</li> <li><i>asinh</i>: Scaling based on inverse hyperbolic sin function. This is approximately linear near the origin, and approximately logarithmic far from it. It has one parameter, the &quot;linear width&quot; <i>a</i>, which controls the extent of the linear-like region, and must be strictly positive. The function is <i>x-&gt;asinh(x/a)</i>.</li> <li><i>symlog</i>: Symmetric logarithmic scale. This is linear near the origin, and positive/negative logarithmic for larger values. It has two parameters, <i>t</i> (a.k.a. <i>linthresh</i>) and <i>s</i> (a.k.a. <i>linscale</i>). Both parameters must be strictly positive. The linear region is in the range <i>-t&lt;x&lt;+t</i>, and the graphical extent of the region from the origin to <i>t</i> is the same as <i>s</i> decades in the logarithmic region.</li>
</ul> 
<p>For those options which have parameters, the values are specified after the name in brackets, e.g. &quot;<i>symlog(10,0.5)</i>&quot;. If the parameters are missing (e.g. &quot;<i>symlog</i>&quot;) some default values are used.</p>
<p>The <i>linear</i> and <i>log</i> options should be self-explanatory. <i>symlog</i> and <i>asinh</i> allow plots over a wide dynamic range like <i>log</i>, but unlike <i>log</i> they can accommodate negative as well as positive values. In both cases scaling near the origin is more or less linear (like x), and scaling far from the origin is more or less logarithmic, (like (log(x) or -log(-x)). The <i>symlog</i> option simply switches between the two regimes at a given threshold, while <i>asinh</i> transitions smoothly. These options were copied from the equivalent functionality in matplotlib.</p>
 <dl> 
<dt><b>xlog=</b><i>true|false</i></dt> 

</dl>
<p>If false (the default), the scale on the X axis is linear, if true it is logarithmic.</p><p>Note this option is <b>deprecated</b> in favour of the <i>xscale</i> option, which offers more flexible axis scaling options.</p>
 <dl> 
<dt><b>ylog=</b><i>true|false</i></dt> 

</dl>
<p>If false (the default), the scale on the Y axis is linear, if true it is logarithmic.</p><p>Note this option is <b>deprecated</b> in favour of the <i>yscale</i> option, which offers more flexible axis scaling options.</p>
 <dl> 
<dt><b>zlog=</b><i>true|false</i></dt> 

</dl>
<p>If false (the default), the scale on the Z axis is linear, if true it is logarithmic.</p><p>Note this option is <b>deprecated</b> in favour of the <i>zscale</i> option, which offers more flexible axis scaling options.</p>
 <dl> 
<dt><b>xflip=</b><i>true|false</i></dt> 

</dl>
<p>If true, the scale on the X axis will increase in the opposite sense from usual (e.g. right to left rather than left to right).</p> <dl> 
<dt><b>yflip=</b><i>true|false</i></dt> 

</dl>
<p>If true, the scale on the Y axis will increase in the opposite sense from usual (e.g. right to left rather than left to right).</p> <dl> 
<dt><b>zflip=</b><i>true|false</i></dt> 

</dl>
<p>If true, the scale on the Z axis will increase in the opposite sense from usual (e.g. right to left rather than left to right).</p> <dl> 
<dt><b>isometric=</b><i>true|false</i></dt> 

</dl>
<p>If set true, the scaling will be the same on the X, Y and Z axes, so that positions retain their natural position in 3-d Cartesian space. If false, the three axes will be scaled independently, so that the positions may be squashed in some directions. This option is ignored if there is a mix of linear and logarithmic axes.</p> <dl> 
<dt><b>xlabel=</b><i>&lt;text&gt;</i></dt> 

</dl>
<p>Gives a label to be used for annotating axis X A default value based on the plotted data will be used if no value is supplied.</p> <dl> 
<dt><b>ylabel=</b><i>&lt;text&gt;</i></dt> 

</dl>
<p>Gives a label to be used for annotating axis Y A default value based on the plotted data will be used if no value is supplied.</p> <dl> 
<dt><b>zlabel=</b><i>&lt;text&gt;</i></dt> 

</dl>
<p>Gives a label to be used for annotating axis Z A default value based on the plotted data will be used if no value is supplied.</p> <dl> 
<dt><b>xcrowd=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Determines how closely the tick marks are spaced on the X axis. The default value is 1, meaning normal crowding. Larger values result in more ticks, and smaller values fewer ticks. Tick marks will not however be spaced so closely that the labels overlap each other, so to get very closely spaced marks you may need to reduce the font size as well.</p> <dl> 
<dt><b>ycrowd=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Determines how closely the tick marks are spaced on the Y axis. The default value is 1, meaning normal crowding. Larger values result in more ticks, and smaller values fewer ticks. Tick marks will not however be spaced so closely that the labels overlap each other, so to get very closely spaced marks you may need to reduce the font size as well.</p> <dl> 
<dt><b>zcrowd=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Determines how closely the tick marks are spaced on the Z axis. The default value is 1, meaning normal crowding. Larger values result in more ticks, and smaller values fewer ticks. Tick marks will not however be spaced so closely that the labels overlap each other, so to get very closely spaced marks you may need to reduce the font size as well.</p> <dl> 
<dt><b>labelangle=</b><i>horizontal|angled|adaptive</i></dt> 

</dl>
<p>Controls the orientation of the numeric labels on the axes. By default the labels are written parallel to the axes as long as they fit, but if they become too crowded they can be angled so they don't overlap. This option controls the choice of parallel or angled labelling.</p><p>The available options are:</p> 
<ul> <li><i>horizontal</i>: axis labels are horizontal</li> <li><i>angled</i>: axis labels are angled</li> <li><i>adaptive</i>: axis labels are horizontal if possible, but angled if necessary to fit more in</li>
</ul> 
 <dl> 
<dt><b>frame=</b><i>true|false</i></dt> 

</dl>
<p>If true, a cube wire frame with labelled axes is drawn to indicate the limits of the plotted 3D region. If false, no wire frame and no axes are drawn.</p> <dl> 
<dt><b>minor=</b><i>true|false</i></dt> 

</dl>
<p>If true, minor tick marks are painted along the axes as well as the major tick marks. Minor tick marks do not have associated grid lines.</p> <dl> 
<dt><b>gridaa=</b><i>true|false</i></dt> 

</dl>
<p>If true, grid lines are drawn with antialiasing. Antialiased lines look smoother, but may take perceptibly longer to draw. Only has any effect for bitmapped output formats.</p> <dl> 
<dt><b>texttype=</b><i>plain|antialias|latex</i></dt> 

</dl>
<p>Determines how to turn label text into characters on the plot. <i>Plain</i> and <i>Antialias</i> both take the text at face value, but <i>Antialias</i> smooths the characters. <i>LaTeX</i> interprets the text as LaTeX source code and typesets it accordingly.</p><p>When not using LaTeX, antialiased text usually looks nicer, but can be perceptibly slower to plot. At time of writing, on MacOS antialiased text seems to be required to stop the writing coming out upside-down for non-horizontal text (MacOS java bug).</p>
 <dl> 
<dt><b>fontsize=</b><i>&lt;int-value&gt;</i></dt> 

</dl>
<p>Size of the text font in points.</p> <dl> 
<dt><b>fontstyle=</b><i>standard|serif|mono</i></dt> 

</dl>
<p>Font style for text.</p><p>The available options are:</p> 
<ul> <li><i>standard</i></li> <li><i>serif</i></li> <li><i>mono</i></li>
</ul> 
 <dl> 
<dt><b>fontweight=</b><i>plain|bold|italic|bold_italic</i></dt> 

</dl>
<p>Font weight for text.</p><p>The available options are:</p> 
<ul> <li><i>plain</i></li> <li><i>bold</i></li> <li><i>italic</i></li> <li><i>bold_italic</i></li>
</ul> 
 <dl> 
<dt><b>xmin=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Minimum value of the data coordinate on the X axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>xmax=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Maximum value of the data coordinate on the X axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>xsub=</b><i>&lt;lo&gt;,&lt;hi&gt;</i></dt> 

</dl>
<p>Defines a normalised adjustment to the data range of the X axis. The value may be specified as a comma-separated pair of two numbers, giving the lower and upper bounds of the range of of interest respectively. This sub-range is applied to the data range that would otherwise be used, either automatically calculated or explicitly supplied; zero corresponds to the lower bound and one to the upper.</p><p>The default value &quot;<i>0,1</i>&quot; therefore has no effect. The range could be restricted to its lower half with the value <i>0,0.5</i>.</p>
 <dl> 
<dt><b>ymin=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Minimum value of the data coordinate on the Y axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>ymax=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Maximum value of the data coordinate on the Y axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>ysub=</b><i>&lt;lo&gt;,&lt;hi&gt;</i></dt> 

</dl>
<p>Defines a normalised adjustment to the data range of the Y axis. The value may be specified as a comma-separated pair of two numbers, giving the lower and upper bounds of the range of of interest respectively. This sub-range is applied to the data range that would otherwise be used, either automatically calculated or explicitly supplied; zero corresponds to the lower bound and one to the upper.</p><p>The default value &quot;<i>0,1</i>&quot; therefore has no effect. The range could be restricted to its lower half with the value <i>0,0.5</i>.</p>
 <dl> 
<dt><b>zmin=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Minimum value of the data coordinate on the Z axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>zmax=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Maximum value of the data coordinate on the Z axis. This sets the value before any subranging is applied. If not supplied, the value is determined from the plotted data.</p> <dl> 
<dt><b>zsub=</b><i>&lt;lo&gt;,&lt;hi&gt;</i></dt> 

</dl>
<p>Defines a normalised adjustment to the data range of the Z axis. The value may be specified as a comma-separated pair of two numbers, giving the lower and upper bounds of the range of of interest respectively. This sub-range is applied to the data range that would otherwise be used, either automatically calculated or explicitly supplied; zero corresponds to the lower bound and one to the upper.</p><p>The default value &quot;<i>0,1</i>&quot; therefore has no effect. The range could be restricted to its lower half with the value <i>0,0.5</i>.</p>
 <dl> 
<dt><b>phi=</b><i>&lt;degrees&gt;</i></dt> 

</dl>
<p>First of the Euler angles, in the ZXZ sequence, defining the rotation of the plotted 3d space. Units are degrees. This is the rotation around the initial Z axis applied before the plot is viewed.</p> <dl> 
<dt><b>theta=</b><i>&lt;degrees&gt;</i></dt> 

</dl>
<p>Second of the Euler angles, in the ZXZ sequence, defining the rotation of the plotted 3d space. Units are degrees. This is the rotation towards the viewer.</p> <dl> 
<dt><b>psi=</b><i>&lt;degrees&gt;</i></dt> 

</dl>
<p>Second of the Euler angles, in the ZXZ sequence, defining the rotation of the plotted 3d space. Units are degrees.</p> <dl> 
<dt><b>zoom=</b><i>&lt;factor&gt;</i></dt> 

</dl>
<p>Sets the magnification factor at which the the plotted 3D region itself is viewed, without affecting its contents. The default value is 1, which means the cube fits into the plotting space however it is rotated. Much higher zoom factors will result in parts of the plotting region and axes being drawn outside of the plotting region (so invisible).</p> <dl> 
<dt><b>xoff=</b><i>&lt;pixels&gt;</i></dt> 

</dl>
<p>Shifts the whole plot within the plotting region by the given number of pixels in the horizontal direction.</p> <dl> 
<dt><b>yoff=</b><i>&lt;pixels&gt;</i></dt> 

</dl>
<p>Shifts the whole plot within the plotting region by the given number of pixels in the vertical direction.</p> <dl> 
<dt><b>zoomaxes=</b><i>[[x][y][z]]</i></dt> 

</dl>
<p>Determines which axes are affected by zoom navigation actions.</p><p>If no value is supplied (the default), the mouse wheel zooms around the center of the cube, and right-button (or CTRL-) drag zooms in the two dimensions most closely aligned with the plane of the screen, with the reference position set by the initial position of the mouse.</p>
<p>If this value is set (legal values are <i>x</i>, <i>y</i>, <i>z</i>, <i>xy</i>, <i>yz</i>, <i>xz</i> and <i>xyz</i>) then all zoom operations are around the cube center and affect the axes named.</p>
 <dl> 
<dt><b>zoomfactor=</b><i>&lt;number&gt;</i></dt> 

</dl>
<p>Sets the amount by which the plot view zooms in or out for each unit of mouse wheel movement. A value of 1 means that mouse wheel zooming has no effect. A higher value means that the mouse wheel zooms faster and a value nearer 1 means it zooms slower. Values below 1 are not permitted.</p> <dl> 
<dt><b>leglabelN=</b><i>&lt;text&gt;</i></dt> 

</dl>
<p>Sets the presentation label for the layer with a given suffix. This is the text which is displayed in the legend, if present. Multiple layers may use the same label, in which case they will be combined to form a single legend entry.</p><p>If no value is supplied (the default), the suffix itself is used as the label.</p>
 <dl> 
<dt><b>layerN=</b><i>&lt;layer-type&gt; &lt;layerN-specific-params&gt;</i></dt> 

</dl>
<p>Selects one of the available plot types for layerN. A plot consists of a plotting surface, set up using the various unsuffixed parameters of the plotting command, and zero or more plot layers. Each layer is introduced by a parameter with the name <i>layer&lt;N&gt;</i> where the suffix &quot;<i>&lt;N&gt;</i>&quot; is a label identifying the layer and is appended to all the parameter names which configure that layer. Suffixes may be any string, including the empty string.</p><p>This parameter may take one of the following values, described in more detail in SUN/256:</p> 
<ul> <li><i>mark</i></li> <li><i>size</i></li> <li><i>sizexy</i></li> <li><i>xyzvector</i></li> <li><i>xyzerror</i></li> <li><i>link2</i></li> <li><i>mark2</i></li> <li><i>poly4</i></li> <li><i>mark4</i></li> <li><i>polygon</i></li> <li><i>label</i></li> <li><i>line3d</i></li> <li><i>contour</i></li> <li><i>spheregrid</i></li>
</ul> 
<p>Each of these layer types comes with a list of type-specific parameters to define the details of that layer, including some or all of the following groups:</p> 
<ul> <li>input table parameters (e.g. <i>inN</i>, <i>icmdN</i>)</li> <li>coordinate params referring to input table columns (e.g. <i>xN</i>, <i>yN</i>)</li> <li>layer style parameters (e.g. <i>shadingN</i>, <i>colorN</i>)</li>
</ul> 
<p>Every parameter notionally carries the same suffix <i>N</i>. However, if the suffix is not present, the application will try looking for a parameter with the same name with no suffix instead. In this way, if several layers have the same value for a given parameter (for instance input table), you can supply it using one unsuffixed parameter to save having to supply several parameters with the same value but different suffixes.</p>
 <dl> 
<dt><b>geomN=</b><i>components|vector|polar</i></dt> 

</dl>
<p>Selects the geometry for coordinates of data in layer <i>N</i>. This determines what parameters must be supplied to specify coordinate data for that layer.</p><p>Options, with the (suffixed) coordinate parameters they require, are:</p> 
<ul> <li><i>components</i>: <i>xN</i> (X coordinate), <i>yN</i> (Y coordinate), <i>zN</i> (Z coordinate)</li> <li><i>vector</i>: <i>xyzN</i> (3-element Cartesian component array)</li> <li><i>polar</i>: <i>lonN</i> (Longitude in decimal degrees), <i>latN</i> (Latitude in decimal degrees), <i>rN</i> (Radial distance)</li>
</ul> 
 <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>

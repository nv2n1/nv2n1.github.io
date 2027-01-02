---
title: "PDL::Graphics::Gnuplot(3)"
name: "pdl-graphics-gnuplot"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-gnuplot/"
description: "PDL::Graphics::Gnuplot – Gnuplot-based plotting for PDL"
---

<p>PDL::Graphics::Gnuplot – Gnuplot-based plotting for PDL</p> <h2>SYNOPSIS</h2>
<pre><code> pdl&gt; use PDL::Graphics::Gnuplot;
 pdl&gt; $x = sequence(101) - 50;
 pdl&gt; gplot($x**2);
 pdl&gt; gplot($x**2,{xr=&gt;[0,50]});
 pdl&gt; gplot( {title =&gt; 'Parabola with error bars'},
       with =&gt; 'xyerrorbars', legend =&gt; 'Parabola',
       $x**2 * 10, abs($x)/10, abs($x)*5 );
 pdl&gt; $xy = zeroes(21,21)-&gt;ndcoords - pdl(10,10);
 pdl&gt; $z = inner($xy, $xy);
 pdl&gt; gplot({title  =&gt; 'Heat map',
             trid   =&gt; 1,
             view   =&gt; [0,0]
            },
            with =&gt; 'image', xvals($z),yvals($z),zeroes($z),$z*2
           );
 pdl&gt; $w = gpwin();                             # constructor
 pdl&gt; $pi    = 3.14159;
 pdl&gt; $theta = zeroes(200)-&gt;xlinvals(0, 6*$pi);
 pdl&gt; $z     = zeroes(200)-&gt;xlinvals(0, 5);
 pdl&gt; $w-&gt;plot3d(cos($theta), sin($theta), $z);
 pdl&gt; $w-&gt;terminfo();                           # get information</code></pre><h2>DESCRIPTION</h2>
<p>This module allows PDL data to be plotted using Gnuplot as a backend for 2D and 3D plotting and image display. Gnuplot (not affiliated with the GNU project) is a venerable, open-source program that produces both interactive and publication-quality plots on many different output devices. It is available through most Linux repositories, on MacOS, and from its website &lt;http://www.gnuplot.info&gt;.</p>
<p>It is not necessary to understand the gnuplot syntax to generate basic, or even complex, plots - though the full syntax is available for advanced users who want the full flexibility of the Gnuplot backend.</p>
<p>For a very quick demonstration of the power of this module, see this YouTube demo video &lt;https://www.youtube.com/watch?v=hUXDQL3rZ_0&gt;, and others on visualisation of tesseract assembly &lt;https://www.youtube.com/watch?v=ykQmNrSKqGQ&gt; and rotation &lt;https://www.youtube.com/watch?v=6tpsPYBrHy0&gt;.</p>
<p>Gnuplot recognizes both hard-copy and interactive plotting devices, and on interactive devices (like X11) it is possible to pan, scale, and rotate both 2-D and 3-D plots interactively. You can also enter graphical data through mouse clicks on the device window. On some hardcopy devices (e.g. &quot;PDF&quot;) that support multipage output, it is necessary to close the device after plotting to ensure a valid file is written out.</p>
<p>&quot;PDL::Graphics::Gnuplot&quot; exports two routines by default: a constructor, gpwin() and a general purpose plot routine, gplot(). Depending on options, gplot() can produce line plots, scatterplots, error boxes, &quot;candlesticks&quot;, images, or any overlain combination of these elements; or perspective views of 3-D renderings such as surface plots.</p>
<p>A call to gplot() looks like:</p>

<pre> gplot({temp_plot_options}, # optional hash ref
      curve_options, data, data, ... ,
      curve_options, data, data, ... );
</pre>
<p>The data entries are columns to be plotted. They are normally an optional ordinate and a required abscissa, but some plot modes can use more columns than that. The collection of columns is called a &quot;tuple&quot;. Each column must be a separate PDL or an ARRAY ref. If all the columns are PDLs, you can add extra dimensions to make threaded collections of curves.</p>
<p>PDL::Graphics::Gnuplot also implements an object oriented interface. Plot objects track individual gnuplot subprocesses. Direct calls to gplot() are tracked through a global object that stores globally set configuration variables.</p>
<p>The gplot() sub (or the plot() method) collects two kinds of options hash: <b>plot options</b>, which describe the overall structure of the plot being produced (e.g. axis specifications, window size, and title), and <b>curve options</b>, which describe the behavior of individual traces or collections of points being plotted. In addition, the module itself supports options that allow direct pass-through of plotting commands to the underlying gnuplot process.</p> <h3>Basic plotting</h3>
<p>Gnuplot generates many kinds of plot, from basic line plots and histograms to scaled labels. Individual plots can be 2-D or 3-D, and different sets of plot styles are supported in each mode. Plots can be sent to a variety of devices; see the description of plot options, below.</p>
<p>You can specify what type of graphics output you want, but in most cases doing nothing will cause a plot to be rendered on your screen: with X windows on UNIX or Linux systems, with an XQuartz window on MacOS, or with a native window on Microsoft Windows.</p>
<p>You select a plot style with the &quot;with&quot; curve option, and feed in columns of data (usually ordinate followed by abscissa). The collection of columns is called a &quot;tuple&quot;. These plots have two columns in their tuples:</p>

<pre> $x = xvals(51)-25; $y = $x**2;
 gplot(with=&gt;'points', $x, $y);  # Draw points on a parabola
 gplot(with=&gt;'lines', $x, $y);   # Draw a parabola
 gplot({title=&gt;&quot;Parabolic fit&quot;},
       with=&gt;&quot;yerrorbars&quot;, legend=&gt;&quot;data&quot;, $x, $y+(random($y)-0.5)*2*$y/20, pdl($y/20),
       with=&gt;&quot;lines&quot;,      legend=&gt;&quot;fit&quot;,  $x, $y);
</pre>
<p>Normal threading rules apply across the arguments to a given plot.</p>
<p>All data are required to be supplied as either PDLs or array refs. If you use an array ref as a data column, then normal threading is disabled. For example:</p>

<pre> $x = xvals(5);
 $y = xvals(5)**2;
 $labels = ['one','two','three','four','five'];
 gplot(with=&gt;'labels',$x,$y,$labels);
</pre>
<p>See below for supported curve styles.</p>
<p><i>Modifying plots</i></p>
<p>Gnuplot is built around a monolithic plot model - it is not possible to add new data directly to a plot without redrawing the entire plot. To support replotting, PDL::Graphics::Gnuplot stores the data you plot in the plot object, so that you can add new data with the &quot;replot&quot; command:</p>

<pre> $w=gpwin(x11);
 $x=xvals(101)/100;
 $y=$x;
 $w-&gt;plot($x,$y);
 $w-&gt;replot($x,$y*$y);
</pre>
<p>For speed, the data are *not* disconnected from their original variables - so this will plot X vs. sqrt(X):</p>

<pre> $x = xvals(101)/100;
 $y = xvals(101)/100;
 $w-&gt;plot($x,$y);
 $y-&gt;inplace-&gt;sqrt;
 $w-&gt;replot();
</pre>
<p><i>Plotting to an image file or device</i></p>
<p>PDL:Graphics::Gnuplot can plot to most of the devices supported by gnuplot itself. You can specify the file type with the &quot;output&quot; method or the object constructor &quot;gplot&quot;. Either one will allow you to name a type of file to produce, and a collection of options speciic to that type of output file.</p>
<p><i>Image plotting</i></p>
<p>Several of the plot styles accept image data. The tuple parameters work the same way as for basic plots, but each &quot;column&quot; is a 2-D PDL rather than a 1-D PDL. As a special case, the &quot;with image&quot; plot style accepts either a 2-D or a 3-D PDL. If you pass in 3-D PDL, the extra dimension can have size 1, 3, or 4. It is interpreted as running across (R,G,B,A) color planes.</p>
<p><i>3-D plotting</i></p>
<p>You can plot in 3-D by setting the plot option &quot;trid&quot; to a true value. Three dimensional plots accept either 1-D or 2-D PDLs as data columns. If you feed in 2-D &quot;columns&quot;, many of the common plot styles will generalize appropriately to 3-D. For example, to plot a 2-D surface as a line grid, you can use the &quot;lines&quot; style and feed in 2-D columns instead of 1-D columns.</p> <h3>Enhanced text</h3>
<p>Most gnuplot output devices include the option to markup &quot;enhanced text&quot;. That means text is interpreted so that you can change its font and size, and insert superscripts and subscripts into labels. Codes are:</p>
<dl> 
<dt>{}</dt> 
<dd>Text grouping - enclose text in braces to group characters, as in LaTeX.</dd> 
<dt>^</dt> 
<dd>Superscript the next character or group (shrinks it slightly too where that is supported).</dd> 
<dt>_</dt> 
<dd>Subscript the next character or group (shrinks it slightly too where that is supported).</dd> 
<dt>@</dt> 
<dd>Phantom box (occupies no width; controls height for super- and subscripting)</dd> 
<dt>&amp;</dt> 
<dd>Controllable-width space, e.g. &amp;amp;{template-string}</dd> 
<dt>~</dt> 
<dd>overstrike -- e.g. ~a{0.8-} overprints '-' on 'a', raised by 0.8xfontsize.</dd> 
<dt>{/[fontname][=fontsize | *fontscale] text}</dt> 
<dd>Change font to (optional) fontname, and optional absolute font size or relative font scale (&quot;fontsize&quot; and &quot;fontscale&quot; are numbers). The space after the size parameter is not rendered.</dd> 
<dt>\</dt> 
<dd>Backslash escapes control characters to render them as themselves.</dd>
</dl> <h3>Unicode text</h3>
<p>Separately to &quot;enhanced&quot; text above, if you wish to include text that is not ASCII, then you will need to pass data that has been UTF-8 encoded. Sample code to achieve this:</p>

<pre>  use utf8;
  use Encode;
  use PDL;
  use PDL::Graphics::Gnuplot;
  use PDL::Constants qw(PI);
  sub plot_sin {
    my ($w, $coeff) = @_;
    my $xrange = [ -2*PI, 2*PI ];
    my $x = zeroes(1e3)-&gt;xlinvals(@$xrange); my $y = sin($coeff * 2 * PI * $x);
    my $title = &quot;y = sin( $coeff * 2π * x )&quot;;
    # to get around sending text through syswrite()
    my $title_octets = encode('UTF-8', $title);
    $w-&gt;plot(with=&gt;'lines', $x, $y, {
      xrange =&gt; $xrange,
      title =&gt; $title_octets, # can not pass $title as-is
    });
  }
</pre> <h3>Color specification</h3>
<p>There are several contexts where you can specify color of plot elements. In those places, you can specify colors exactly as in the Gnuplot manual, or more tersely. In general, a color spec can be any one of the following:</p>
<dl> 
<dt>- an integer</dt> 
<dd>This specifies a recognizable unique color in the same order as used by the plotting engine.</dd> 
<dt>- the name of a color</dt> 
<dd>(e.g. &quot;blue&quot;). Supported color names are listed in the variable @Alien::Gnuplot::colors.</dd> 
<dt>- an RGB value string</dt> 
<dd>Strings have the form &quot;#RRGGBB&quot;, where the &quot;#&quot; is literal and the RR, GG, and BB are hexadecimal bytes.</dd> 
<dt>- the word &quot;palette&quot;</dt> 
<dd>&quot;palette&quot; indicates that color is to be drawn from the scaled colorbar palette (which you can set with the &quot;clut&quot; plot option), by lookup using an additional column in the associated data tuple.</dd> 
<dt>- the word &quot;variable&quot;</dt> 
<dd>&quot;variable&quot; indicates that color is to be drawn from the integer plotting colors used by the plotting engine, indexed by an additional column in the associated data tuple.</dd> 
<dt>- the phrase &quot;rgb variable&quot;</dt> 
<dd>&quot;rgb variable&quot; indicates that color is to be directly specified by a 24 bit integer specifying 8-bit values for (from most significant byte to least significant byte) R, G, and B in the output color. The integer is drawn from an additional column in the associated data tuple.</dd>
</dl> <h3>Plot styles supported</h3>
<p>Gnuplot itself supports a wide range of plot styles, and all are supported by PDL::Graphics::Gnuplot. Most of the basic plot styles collect tuples of 1-D columns in 2-D mode (for ordinary plots), or either 1-D or 2-D &quot;columns&quot; in 3-D mode (for grid surface plots and such). Image modes always collect tuples made of 2-D &quot;columns&quot;.</p>
<p>You can pass in 1-D columns as either PDLs or ARRAY refs. That is important for plot types (such as &quot;labels&quot;) that require a collection of strings rather than numeric data.</p>
<p>Each plot style can by modified to support particular colors or line style options. These modifications get passed in as curve options (see below). For example, to plot a blue line you can use &quot;with=&gt;'lines',lc=&gt;'blue'&quot;. To match the autogenerated style of a particular line you can use the &quot;ls&quot; curve option.</p>
<p>The GNuplot plot styles supported are:</p>
<ul> <li>&quot;boxerrorbars&quot; - combo of &quot;boxes&quot; and &quot;yerrorbars&quot;, below (2D)</li> <li>&quot;boxes&quot; - simple boxes around regions on the plot (2D)</li> <li>&quot;boxxyerrorbars&quot; - Render X and Y error bars as boxes (2D)</li> <li>&quot;candlesticks&quot; - Y error bars with inner and outer limits (2D)</li> <li>&quot;circles&quot; - circles with variable radius at each point: X/Y/radius (2D)</li> <li>&quot;dots&quot; - tiny points (&quot;dots&quot;) at each point, e.g. for scatterplots (2D/3D)</li> <li>&quot;ellipses&quot; - ellipses. Accepts X/Y/major/minor/angle (2D)</li> <li>&quot;filledcurves&quot; - closed polygons or axis-to-line filled shapes (2D)</li> <li>&quot;financebars&quot; - financial style plot. Accepts date/open/low/high/close (2D)</li> <li>&quot;fsteps&quot; - square bin plot; delta-Y, then delta-X (see &quot;steps&quot;, &quot;histeps&quot;) (2D)</li> <li>&quot;histeps&quot; - square bin plot; plateaus centered on X coords (see &quot;fsteps&quot;, &quot;steps&quot;) (2D)</li> <li>&quot;histogram&quot; - binned histogram of dataset (not direct plot; see &quot;newhistogram&quot;) (2D)</li> <li>&quot;fits&quot; - (PDL-specific) renders FITS image files in scientific coordinates</li> <li>&quot;image&quot; - Takes (i), (x,y,i), or (x,y,z,i). See &quot;rgbimage&quot;, &quot;rgbalpha&quot;, &quot;fits&quot;. (2D/3D)</li> <li>&quot;impulses&quot; - vertical line from axis to the plotted point (2D/3D)</li> <li>&quot;labels&quot; - Text labels at specified locations all over the plot (2D/3D)</li> <li>&quot;lines&quot; - regular line plot (2D/3D)</li> <li>&quot;linespoints&quot; - line plot with symbols at plotted points (2D/3D)</li> <li>&quot;newhistogram&quot; - multiple-histogram-friendly histogram style (see &quot;histogram&quot;) (2D)</li> <li>&quot;points&quot; - symbols at plotted points (2D/3D)</li> <li>&quot;rgbalpha&quot; - R/G/B color image with variable transparency (2D/3D)</li> <li>&quot;rgbimage&quot; - R/G/B color image (2D/3D)</li> <li>&quot;steps&quot; - square bin plot; delta-X, then delta-Y (see &quot;fsteps&quot;, &quot;histeps&quot;) (2D)</li> <li>&quot;vectors&quot; - Small arrows: (x,y,[z]) -&gt; (x+dx,y+dy,[z+dz]) (2D/3D)</li> <li>&quot;xerrorbars&quot; - points with X error bars (&quot;T&quot; form) (2D)</li> <li>&quot;xyerrorbars&quot; - points with both X and Y error bars (&quot;T&quot; form) (2D)</li> <li>&quot;yerrorbars&quot; - points with Y error bars (&quot;T&quot; form) (2D)</li> <li>&quot;xerrorlines&quot; - line plot with X errorbars at each point. (2D)</li> <li>&quot;xyerrorlines&quot; - line plot with XY errorbars at each point. (2D)</li> <li>&quot;yerrorlines&quot; - line plot with Y error limits at each point. (2D)</li> <li>&quot;pm3d&quot; - three-dimensional variable-position surface plot</li>
</ul> <h3>Options arguments</h3>
<p>The plot options are parameters that affect the whole plot, like the title of the plot, the axis labels, the extents, 2d/3d selection, etc. All the plot options are described below in &quot;Plot Options&quot;. Plot options can be set in the plot object, or passed to the plotting methods directly. Plot options can be passed in as a leading interpolated hash, as a leading hash ref, or as a trailing hash ref in the argument list to any of the main plotting routines (&quot;gplot&quot;, &quot;plot&quot;, &quot;image&quot;, etc.).</p>
<p>The curve options are parameters that affect only one curve in particular. Each call to plot() can contain many curves, and options for a particular curve <i>precede</i> the data for that curve in the argument list. The actual type of curve (the &quot;with&quot; option) is persistent, but all other curve options and modifiers are not. An example:</p>

<pre> gplot( with =&gt; 'points',  $x, $a,
        {axes=&gt; x1y2},     $x, $b,
        with =&gt; 'lines',   $x, $c );
</pre>
<p>This plots 3 curves: $a vs. $x plotted with points on the main y-axis (this is the default), $b vs. $x plotted with points on the secondary y axis, and $c vs. $x plotted with lines on the main y-axis (the default). Note that the curve options can be supplied as either an inline hash or a hash ref.</p>
<p>All the curve options are described below in &quot;Curve Options&quot;.</p>
<p>If you want to plot multiple curves of the same type without setting any curve options explicitly, you must include an empty hash ref between the tuples for subsequent lines, as in:</p>

<pre> gplot( $x, $a, {}, $x, $b, {}, $x, $c );
</pre> <h3>Data arguments</h3>
<p>Following the curve options in the plot() argument list is the actual data being plotted. Each output data point is a &quot;tuple&quot; whose size varies depending on what is being plotted. For example if we're making a simple 2D x-y plot, each tuple has 2 values; if we're making a 3d plot with each point having variable size and color, each tuple has 5 values (x,y,z,size,color). Each tuple element must be passed separately. For ordinary 2-D plots, the 0 dim of the tuple elements runs across plotted point. PDL threading is active, so you can plot multiple curves with similar curve options on a normal 2-D plot, just by stacking data inside the passed-in PDLs. (An exception is that threading is disabled if one or more of the data elements is a list ref).</p>
<p><i>PDLs vs array refs</i></p>
<p>The usual way to pass in data is as a PDL -- one PDL per column of data in the tuple. But strings, in particular, cannot easily be hammered into PDLs. Therefore any column in each tuple can be an array ref containing values (either numeric or string). The column is interpreted using the usual polymorphous cast-behind-your-back behavior of Perl. For the sake of sanity, if even one array ref is present in a tuple, then threading is disabled in that tuple: everything has to have a nice 1-D shape.</p>
<p><i>Implicit domains</i></p>
<p>When making a simple 2D plot, if exactly 1 dimension is missing, PDL::Graphics::Gnuplot will use sequence(N) as the domain. This is why code like &quot;plot(pdl(1,5,3,4,4) )&quot; works. Only one PDL is given here, but the plot type (&quot;lines&quot; by default) requires 2 elements per tuple. We are thus exactly 1 ndarray short; sequence(5) is used as the missing domain PDL. This is thus equivalent to &quot;plot(sequence(5), pdl(1,5,3,4,4) )&quot;.</p>
<p>If plotting in 3d or displaying an image, an implicit domain will be used if we are exactly 2 ndarrays short. In this case, PDL::Graphics::Gnuplot will use a 2D grid as a domain. Example:</p>

<pre> my $xy = zeros(21,21)-&gt;ndcoords - pdl(10,10);
 gplot({'3d' =&gt; 1},
        with =&gt; 'points', inner($xy, $xy));
 gplot( with =&gt; 'image',  sin(rvals(51,51)) );
</pre>
<p>Here the only given ndarray has dimensions (21,21). This is a 3D plot, so we are exactly 2 ndarrays short. Thus, PDL::Graphics::Gnuplot generates an implicit domain, corresponding to a 21-by-21 grid.</p>
<p>&quot;PDL::Graphics::Gnuplot&quot; requires explicit separators between tuples for different plots, so it is always clear from the arguments you pass in just how many columns you are supplying. For example, &quot;plot($a,$b)&quot; will plot $b vs. $a. If you actually want to plot an overlay of both $a and $b against array index, you want &quot;plot($a,{},$b)&quot; instead. The &quot;{}&quot; is a hash ref containing a collection of all the curve options that you are changing between the two curves -- in this case, zero of them.</p> <h3>Images</h3>
<p>PDL::Graphics::Gnuplot supports four styles of image plot, via the &quot;with&quot; curve option.</p>
<p>The &quot;image&quot; style accepts a single image plane and displays it using the palette (pseudocolor map) that is specified in the plot options for that plot. As a special case, if you supply as data a (3xWxH) or (WxHx3) PDL it is treated as an RGB image and displayed with the &quot;rgbimage&quot; style (below), provided there are at least 5 pixels in each of the other two dimensions (just to be sure). For quick image display there is also an &quot;image&quot; method:</p>

<pre> use PDL::Graphics::Gnuplot qw/image gplot/;
 $im = sin(rvals(51,51)/2);
 image( $im );                # display the image
 gplot( with=&gt;'image', $im );  # display the image (longer form)
</pre>
<p>The colors are autoscaled in both cases. To set a particular color range, use the 'cbrange' plot option:</p>

<pre> image( {cbrange=&gt;[0,1]}, $im );
</pre>
<p>You can plot rgb images directly with the image style, just by including a 3rd dimension of size 3 on your image:</p>

<pre> $rgbim = pdl( xvals($im), yvals($im),rvals($im)/sqrt(2));
 image( $rgbim );                # display an RGB image
 gplot( with=&gt;'image', $rgbim ); # display an RGB image (longer form)
</pre>
<p>Some additional plot styles exist to specify RGB and RGB transparent forms directly. These are the &quot;with&quot; styles &quot;rgbimage&quot; and &quot;rgbalpha&quot;. For each of them you must specify the channels as separate PDLs:</p>

<pre> gplot( with=&gt;'rgbimage', $rgbim-&gt;dog );               # RGB  the long way
 gplot( with=&gt;'rgbalpha', $rgbim-&gt;dog, 255*($im&gt;0) );  # RGBA the long way
</pre>
<p>According to the gnuplot specification you can also give X and Y values for each pixel, as in</p>

<pre> gplot( with=&gt;'image', xvals($im), yvals($im), $im )
</pre>
<p>but this appears not to work properly for anything more complicated than a trivial matrix of X and Y values.</p>
<p>PDL::Graphics::Gnuplot provides a &quot;fits&quot; plot style that interprets World Coordinate System (WCS) information supplied in the header of the scientific image format FITS. The image is displayed in rectified scientific coordinates, rather than in pixel coordinates. You can plot FITS images in scientific coordinates with</p>

<pre> gplot( with=&gt;'fits', $fitsdata );
</pre>
<p>The fits plot style accepts a curve option &quot;resample&quot; (which may be abbreviated), that allows you to downsample and/or rectify the image before it is passed to the Gnuplot back-end. This is useful either to cut down on the burden of transferring large blocks of image data or to rectify images with nonlinear WCS transformations in their headers. (gnuplot itself has a bug that prevents direct rendering of images in nonlinear coordinates).</p>

<pre> gplot( with=&gt;'fits', res=&gt;1, $fitsdata );
 gplot( with=&gt;'fits', res=&gt;[200], $fitsdata );
 gplot( with=&gt;'fits', res=&gt;[100,400],$fitsdata );
</pre>
<p>to specify that the output are to be resampled onto a square 1024x1024 grid, a 200x200 grid, or a 100x400 grid, respectively. The resample sizes must be positive integers. A true non-ref value will be treated as 1024x1024.</p> <h3>Interactivity</h3>
<p>Several of the graphical backends of Gnuplot are interactive, allowing you to pan, zoom, rotate and measure the data interactively in the plot window. See the Gnuplot documentation for details about how to do this. Some terminals (such as &quot;wxt&quot;) are persistently interactive. Other terminals (such as &quot;x11&quot;) maintain their interactivity only while the underlying gnuplot process is active -- i.e. until another plot is created with the same PDL::Graphics::Gnuplot object, or until the perl process exits (whichever comes first). Still others (the hardcopy devices) aren't interactive at all.</p>
<p>Some interactive devices (notably &quot;wxt&quot; and &quot;x11&quot;) also support mouse input: you can write PDL scripts that accept and manipulate graphical input from the plotted window.</p> <h2>PLOT OPTIONS</h2>
<p>Gnuplot controls plot style with &quot;plot options&quot; that configure and specify virtually all aspects of the plot to be produced. Plot options are tracked as stored state in the PDL::Graphics::Gnuplot object. You can set them by passing them in to the constructor, to an &quot;options&quot; method, or to the &quot;plot&quot; method itself.</p>
<p>Nearly all the underlying Gnuplot plot options are supported, as well as some additional options that are parsed by the module itself for convenience.</p>
<p>There are many, many plot options. For convenience, we've grouped them by general category below. Each group has a heading &quot;POs for &lt;foo&gt;&quot;, describing the category. You can skip below them all if you want to read about curve options or other aspects of PDL::Graphics::Gnuplot.</p> <h3>POs for Output: terminal, termoption, output, device, hardcopy</h3>
<p>You can send plots to a variety of different devices; Gnuplot calls devices &quot;terminals&quot;. With the object-oriented interface, you must set the output device with the constructor &quot;PDL::Graphics::Gnuplot::new&quot; (or the exported constructor &quot;gpwin&quot;) or the &quot;output&quot; method. If you use the simple non-object interface, you can set the output with the &quot;terminal&quot;, &quot;termoption&quot;, and &quot;output&quot; plot options.</p>
<p>&quot;terminal&quot; sets the output device type for Gnuplot, and &quot;output&quot; sets the actual output file or window number.</p>
<p>&quot;device&quot; and &quot;hardcopy&quot; are for convenience. &quot;device&quot; offers a PGPLOT-style device specifier in &quot;filename/device&quot; format (the &quot;filename&quot; gets sent to the &quot;output&quot; option, the &quot;device&quot; gets sent to the &quot;terminal&quot; option). &quot;hardcopy&quot; takes an output file name, attempts to parse out a file suffix and infer a device type. &quot;hardcopy&quot; also uses a common set of terminal options needed to fill an entire letter page with a plot.</p>
<p>For finer grained control of the plotting environment, you can send &quot;terminal options&quot; to Gnuplot. If you set the terminal directly with plot options, you can include terminal options by interpolating them into a string, as in &quot;terminal jpeg interlace butt crop&quot;, or you can use the constructor &quot;new&quot; (also exported as &quot;gpwin&quot;), which parses terminal options as an argument list.</p>
<p>The routine &quot;PDL::Graphics::Gnuplot::terminfo&quot; prints a list of all available terminals or, if you pass in a terminal name, options accepted by that terminal.</p> <h3>POs for Titles</h3>
<p>The options described here are</p>
<dl> 
<dt>title</dt> 
 
<dt>xlabel</dt> 
 
<dt>x2label</dt> 
 
<dt>ylabel</dt> 
 
<dt>y2label</dt> 
 
<dt>zlabel</dt> 
 
<dt>cblabel</dt> 
 
<dt>key</dt> 

</dl>
<p>Gnuplot supports &quot;enhanced&quot; text escapes on most terminals; see &quot;text&quot;, below.</p>
<p>The &quot;title&quot; option lets you set a title for the whole plot.</p>
<p>Individual plot components are labeled with the &quot;label&quot; options. &quot;xlabel&quot;, &quot;x2label&quot;, &quot;ylabel&quot;, and &quot;y2label&quot; specify axis titles for 2-D plots. The &quot;zlabel&quot; works for 3-D plots. The &quot;cblabel&quot; option sets the label for the color box, in plot types that have one (e.g. image display).</p>
<p>(Don't be confused by &quot;clabel&quot;, which doesn't set a label at all, rather specifies the printf format used by contour labels in contour plots.)</p>
<p>&quot;key&quot; controls where the plot key (that relates line/symbol style to label) is placed on the plot. It takes a scalar boolean indicating whether to turn the key on (with default values) or off, or an array ref containing any of the following arguments (all are optional) in the order listed:</p>
<ul> <li>( on | off ) - turn the key on or off</li> <li>( inside | outside | lmargin | rmargin | tmargin | bmargin | at &lt;pos&gt; ) <p>These keywords set the location of the key -- &quot;inside/outside&quot; is relative to the plot border; the margin keywords indicate location in the margins of the plot; and at &lt;pos&gt; (where &lt;pos&gt; is a comma-delimited string containing (x,y): &quot;key=&gt;[at=&gt;&quot;0.5,0.5&quot;]&quot;) is an exact location to place the key.</p> </li> <li>( left | right | center ) ( top | bottom | center ) - horiz./vert. alignment</li> <li>( vertical | horizontal ) - stacking direction within the key</li> <li>( Left | Right ) - justification of plot labels within the key (note case)</li> <li>[no]reverse - switch order of label and sample line</li> <li>[no]invert - invert the stack order of the labels</li> <li>samplen &lt;length&gt; - set the length of the sample lines</li> <li>spacing &lt;dist&gt; - set the spacing between adjacent labels in the list</li> <li>[no]autotitle - control whether labels are generated when not specified</li> <li>title &quot;&lt;text&gt;&quot; - set a title for the key</li> <li>[no]enhanced - override terminal settings for enhanced text interpretation</li> <li>font &quot;&lt;face&gt;,&lt;size&gt;&quot; - set font for the labels</li> <li>textcolor &lt;colorspec&gt;</li> <li>[no]box linestyle &lt;ls&gt; linetype &lt;lt&gt; linewidth &lt;lw&gt; - control box around the key</li>
</ul> <h3>POs for axes, grids, &amp; borders</h3>
<p>The options described here are</p>
<dl> 
<dt>grid</dt> 
 
<dt>xzeroaxis</dt> 
 
<dt>x2zeroaxis</dt> 
 
<dt>yzeroaxis</dt> 
 
<dt>y2zeroaxis</dt> 
 
<dt>zzeroaxis</dt> 
 
<dt>border</dt> 

</dl>
<p>Normally, tick marks and their labels are applied to the border of a plot, and no extra axes (e.g. the y=0 line) nor coordinate grids are shown. You can specify which (if any) zero axes should be drawn, and which (if any) borders should be drawn.</p>
<p>The &quot;border&quot; option controls whether the plot itself has a border drawn around it. You can feed it a scalar boolean value to indicate whether borders should be drawn around the plot -- or you can feed in a list ref containing options. The options are all optional but must be supplied in the order given.</p>
<ul> <li>&lt;integer&gt; - packed bit flags for which border lines to draw <p>The default if you set a true value for &quot;border&quot; is to draw all border lines. You can feed in a single integer value containing a bit mask, to draw only some border lines. From LSB to MSB, the coded lines are bottom, left, top, right for 2D plots -- e.g. 5 will draw bottom and top borders but neither left nor right.</p> <p>In three dimensions, 12 bits are used to describe the twelve edges of a cube surrounding the plot. In groups of three, the first four control the bottom (xy) plane edges in the same order as in the 2-D plots; the middle four control the vertical edges that rise from the clockwise end of the bottom plane edges; and the last four control the top plane edges.</p> </li> <li>( back | front ) - draw borders first or last (controls hidden line appearance)</li> <li>linewidth &lt;lw&gt;, linestyle &lt;ls&gt;, linetype &lt;lt&gt; <p>These are Gnuplot's usual three options for line control.</p> </li>
</ul>
<p>The &quot;grid&quot; option indicates whether gridlines should be drawn on each axis. It takes an array ref of arguments, each of which is either &quot;no&quot; or &quot;m&quot; or &quot;&quot;, followed by an axis name and &quot;tics&quot; -- e.g. &quot;grid=&gt;[&quot;noxtics&quot;,&quot;ymtics&quot;]&quot; draws no X gridlines and draws (horizontal) Y gridlines on Y axis major and minor tics, while &quot;grid=&gt;[&quot;xtics&quot;,&quot;ytics&quot;]&quot; or &quot;grid=&gt;[&quot;xtics ytics&quot;]&quot; will draw both vertical (X) and horizontal (Y) grid lines on major tics.</p>
<p>To draw a coordinate grid with default values, set &quot;grid=&gt;1&quot;. For more control, feed in an array ref with zero or more of the following parameters, in order:</p>
<p>The &quot;zeroaxis&quot; keyword indicates whether to actually draw each axis line at the corresponding zero along its indicated dimension. For example, to draw the X axis (y=0), use &quot;xzeroaxis=&gt;1&quot;. If you just want the axis turned on with default values, you can feed in a Boolean scalar; if you want to set its parameters, you can feed in an array ref containing linewidth, linestyle, and linetype (with appropriate parameters for each), e.g. &quot;xzeroaxis=&gt;[linewidth=&gt;2]&quot;.</p> <h3>POs for axis range and mode</h3>
<p>The options described here are</p>
<dl> 
<dt>xrange</dt> 
 
<dt>x2range</dt> 
 
<dt>yrange</dt> 
 
<dt>y2range</dt> 
 
<dt>zrange</dt> 
 
<dt>rrange</dt> 
 
<dt>cbrange</dt> 
 
<dt>trange</dt> 
 
<dt>urange</dt> 
 
<dt>vrange</dt> 
 
<dt>autoscale</dt> 
 
<dt>logscale</dt> 

</dl>
<p>Gnuplot accepts explicit ranges as plot options for all axes. Each option accepts an array ref with (min, max). If either min or max is missing, then the opposite limit is autoscaled. The x and y ranges refer to the usual ordinate and abscissa of the plot; x2 and y2 refer to alternate ordinate and abscissa; z if for 3-D plots; r is for polar plots; t, u, and v are for parametric plots. cb is for the color box on plots that include it (see &quot;color&quot;, below).</p>
<p>&quot;rrange&quot; is used for radial coordinates (which are accessible using the &quot;mapping&quot; plot option, below).</p>
<p>&quot;cbrange&quot; (for 'color box range') sets the range of values over which palette colors (either gray or pseudocolor) are matched. It is valid in any color-mapped plot (including images or palette-mapped lines or points), even if no color box is being displayed for this plot.</p>
<p>&quot;trange&quot;, &quot;urange&quot;, and &quot;vrange&quot; set ranges for the parametric coordinates if you are plotting a parametric curve.</p>
<p>By default all axes are autoscaled unless you specify a range on that axis, and partially (min or max) autoscaled if you specify a partial range on that axis. &quot;autoscale&quot; allows more explicit control of how autoscaling is performed, on an axis-by-axis basis. It accepts a hash ref, each element of which specifies how a single axis should be autoscaled. Each keyword contains an axis name followed by one of &quot;fix&quot;, &quot;min&quot;, &quot;max&quot;, &quot;fixmin&quot;, or &quot;fixmax&quot;. You can set all the axes at once by setting the keyword name to ' '. Examples:</p>

<pre> autoscale=&gt;{x=&gt;'max',y=&gt;'fix'};
</pre>
<p>There is an older array ref syntax which is deprecated but still accepted.</p>
<p>To not autoscale an axis at all, specify a range for it. The fix style of autoscaling forces the autoscaler to use the actual min/max of the data as the limit for the corresponding axis -- by default the axis gets extended to the next minor tic (as set by the autoticker or by a tic specification, see below).</p>
<p>&quot;logscale&quot; allows you to turn on logarithmic scaling for any or all axes, and to set the base of the logarithm. It takes an array ref, the first element of which is a string mushing together the names of all the axes to scale logarithmically, and the second of which is the base of the logarithm: &quot;logscale=&gt;[xy=&gt;10]&quot;. You can also leave off the base if you want base-10 logs: &quot;logscale=&gt;['xy']&quot;.</p> <h3>POs for Axis tick marks</h3>
<p>The options described here are</p>
<dl> 
<dt>xtics</dt> 
 
<dt>x2tics</dt> 
 
<dt>ytics</dt> 
 
<dt>y2tics</dt> 
 
<dt>ztics</dt> 
 
<dt>cbtics</dt> 
 
<dt>mxtics</dt> 
 
<dt>mx2tics</dt> 
 
<dt>mytics</dt> 
 
<dt>my2tics</dt> 
 
<dt>mztics</dt> 
 
<dt>mcbtics</dt> 

</dl>
<p>Axis tick marks are called &quot;tics&quot; within Gnuplot, and they are extensively controllable via the &quot;{axis}tics&quot; options. In particular, major and minor ticks are supported, as are arbitrarily variable length ticks, non-equally spaced ticks, and arbitrarily labelled ticks. Support exists for time formatted ticks (see &quot;POs for time data values&quot; below).</p>
<p>By default, gnuplot will automatically place major and minor ticks. You can turn off ticks on an axis by setting the appropriate {foo}tics option to a defined, false scalar value (e.g. &quot;xtics=&gt;0&quot;). If you want to set major tics to happen at a regular specified intervals, you can set the appropriate tics option to a nonzero scalar value (e.g. &quot;xtics=&gt;2&quot; to specify a tic every 2 units on the X axis). To use default values for the tick positioning, specify an empty hash or array ref (e.g. &quot;xtics=&gt;{}&quot;), or a string containing only whitespace (e.g. &quot;xtics=&gt;' '&quot;).</p>
<p>If you prepend an 'm' to any tics option, it affects minor tics instead of major tics (major tics typically show units; minor tics typically show fractions of a unit).</p>
<p>Each tics option can accept a hash ref containing options to pass to Gnuplot. You can also pass in a snippet of gnuplot command, as either a string or an array ref -- but those techniques are deprecated and may disappear in a future version of &quot;PDL:Graphics::Gnuplot&quot;.</p>
<p>The keywords are case-insensitive and may be abbreviated, just as with other option types. They are:</p>
<ul> <li>axis - set to 1 to place tics on the axis (the default)</li> <li>border - set to 1 to place tics on the border (not the default)</li> <li>mirror - set to 1 to place mirrored tics on the opposite axis/border (the default, unless an alternate axis interferes -- e.g. y2)</li> <li>in - set to 1 to draw tics inward from the axis/border</li> <li>out - set to 1 to draw tics outward from the axis/border</li> <li>scale - multiplier on tic length compared to the default <p>If you pass in undef, tics get the default length. If you pass in a scalar, major tics get scaled. You can pass in an array ref to scale minor tics too.</p> </li> <li>rotate - turn label text by the given angle (in degrees) on the drawing plane</li> <li>offset - offset label text from default position, (units: characters; requires array ref containing x,y)</li> <li>locations - sets tic locations. Gets an array ref: [incr], [start, incr], or [start, incr, stop].</li> <li>labels - sets tic locations explicitly, with text labels for each. If you specify both &quot;locations&quot; and &quot;labels&quot;, you get both sets of tics on the same axis. <p>The labels should be a nested array ref that is a collection of duals or triplets. Each dual or triplet should contain [label, position, minorflag], as in &quot;labels=&gt;[[&quot;one&quot;,1,0],[&quot;three-halves&quot;,1.5,1],[&quot;two&quot;,2,0]]&quot;.</p> </li> <li>format - printf-style format string for tic labels. There are some extensions to the gnuplot format tags -- see the gnuplot manual. Gnuplot 4.8 and higher have %h, which works like %g but uses extended text formatting if it is available.</li> <li>font - set font name and size (system font name)</li> <li>rangelimited - set to 1 to limit tics to the range of values actually present in the plot</li> <li>textcolor - set the color of the tick labels (see &quot;Color specification&quot;)</li>
</ul>
<p>For example, to turn on inward mirrored X axis ticks with diagonal Arial 9 text, use:</p>

<pre> xtics =&gt; {axis=&gt;1,mirror=&gt;1,in=&gt;1,rotate=&gt;45,font=&gt;'Arial,9'}
</pre>
<p>or</p>

<pre> xtics =&gt; ['axis','mirror','in','rotate by 45','font &quot;Arial,9&quot;']
</pre> <h3>POs for time data values</h3>
<p>The options described here are</p>
<dl> 
<dt>xmtics</dt> 
 
<dt>x2mtics</dt> 
 
<dt>ymtics</dt> 
 
<dt>y2mtics</dt> 
 
<dt>zmtics</dt> 
 
<dt>cbmtics</dt> 
 
<dt>xdtics</dt> 
 
<dt>x2dtics</dt> 
 
<dt>ydtics</dt> 
 
<dt>y2dtics</dt> 
 
<dt>zdtics</dt> 
 
<dt>cbdtics</dt> 
 
<dt>xdata</dt> 
 
<dt>x2data</dt> 
 
<dt>ydata</dt> 
 
<dt>y2data</dt> 
 
<dt>zdata</dt> 
 
<dt>cbdata</dt> 

</dl>
<p>Gnuplot contains support for plotting absolute time and date on any of its axes, with conventional formatting. There are three main methods, which are mutually exclusive (i.e. you should not attempt to use two at once on the same axis).</p>
<dl> 
<dt><b>Plotting timestamps using UNIX times</b></dt> 
<dd>You can set any axis to plot timestamps rather than numeric values by setting the corresponding &quot;data&quot; plot option to &quot;time&quot;, e.g. &quot;xdata=&gt;&quot;time&quot;&quot;. If you do so, then numeric values in the corresponding data are interpreted as UNIX time (seconds since the UNIX epoch, neglecting leap seconds). No provision is made for UT&quot;-&quot;TAI conversion. You can format how the times are plotted with the &quot;format&quot; option in the various &quot;tics&quot; options(above). Output specifiers should be in UNIX <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) format -- for example, &quot;xdata=&gt;&quot;time&quot;,xtics=&gt;{format=&gt;&quot;%Y-%b-%dT%H:%M:%S&quot;}&quot; will plot UNIX times as ISO timestamps in the ordinate. <p>Due to limitations within gnuplot, the time resolution in this mode is limited to 1 second - if you want fractional seconds, you must use numerically formatted times (and/or create your own tick labels using the &quot;labels&quot; suboption to the &quot;?tics&quot; option.</p> <p><b>Timestamp format specifiers</b></p> <p>Time format specifiers use the following printf-like codes:</p> </dd>
</dl> <ul> <li><b>Year A.D.</b>: %Y is 4-digit year; %y is 2-digit year (1969-2068)</li> <li><b>Month of year</b>: %m: 01-12; %b or %h: abrev. name; %B: full name</li> <li><b>Week of year</b>: %W (week starting Monday); %U (week starting Sunday)</li> <li><b>Day of year</b>: %j (1-366; boundary is midnight)</li> <li><b>Day of month</b>: %d (01-31)</li> <li><b>Day of week</b>: %w (0-6, Sunday=0), %a (abrev. name), %A (full name)</li> <li><b>Hour of day</b>: %k (0-23); %H (00-23); %l (1-12); %I (01-12)</li> <li><b>Am/pm</b>: %p (&quot;am&quot; or &quot;pm&quot;)</li> <li><b>Minute of hour</b>: %M (00-60)</li> <li><b>Second of minute</b>: %S (0-60)</li> <li><b>Total seconds since start of 2000 A.D.</b>: %s</li> <li><b>Timestamps</b>: %T (same as &quot;%H:%M:%S&quot;); %R (same as &quot;%H:%M&quot;); %r (same as &quot;%I:%M:%S %p&quot;)</li> <li><b>Datestamps</b>: %D (same as &quot;%m/%d/%y&quot;); %F (same as &quot;%Y-%m-%d&quot;)</li> <li><b>ISO timestamps</b>: use &quot;%DT%T&quot;.</li>
</ul> 
<dl> 
<dt><b>day-of-week plotting</b></dt> 
<dd>If you just want to plot named days of the week, you can instead use the &quot;dtics&quot; options set plotting to day of week, where 0 is Sunday and 6 is Saturday; values are interpreted modulo 7. For example, &quot;xmtics=&gt;1,xrange=&gt;[-4,9]&quot; will plot two weeks from Wednesday to Wednesday. As far as output format goes, this is exactly equivalent to using the %w option with full formatting - but you can treat the numeric range in terms of weeks rather than seconds.</dd> 
<dt><b>month-of-year plotting</b></dt> 
<dd>The &quot;mtics&quot; options set plotting to months of the year, where 1 is January and 12 is December, so &quot;xdtics=&gt;1, xrange=&gt;[0,4]&quot; will include Christmas through Easter. This is exactly equivalent to using the %d option with full formatting - but you can treat the numeric range in terms of months rather than seconds.</dd>
</dl> <h3>POs for location/size</h3>
<p>The options described here are</p>
<dl> 
<dt>tmargin</dt> 
 
<dt>bmargin</dt> 
 
<dt>lmargin</dt> 
 
<dt>rmargin</dt> 
 
<dt>offsets</dt> 
 
<dt>origin</dt> 
 
<dt>size</dt> 
 
<dt>justify</dt> 
 
<dt>clip</dt> 

</dl>
<p>Adjusting the size, location, and margins of the plot on the plotting surface is something of a null operation for most single plots -- but you can tweak the placement and size of the plot with these options. That is particularly useful for multiplots, where you might like to make an inset plot or to lay out a set of plots in a custom way.</p>
<p>The margin options accept scalar values -- either a positive number of character heights or widths of margin around the plot compared to the edge of the device window, or a string that starts with &quot;at screen &quot; and interpolates a number containing the fraction of the plot window offset. The &quot;at screen&quot; technique allows exact plot placement and is an alternative to the &quot;origin&quot; and &quot;size&quot; options below.</p>
<p>The &quot;offsets&quot; option allows you to put an empty boundary around the data, inside the plot borders, in an autosacaled graph. The offsets only affect the x1 and y1 axes, and only in 2D plot commands. &quot;offsets&quot; accepts an array ref with four values for the offsets, which are given in scientific (plotted) axis units.</p>
<p>The &quot;origin&quot; option lets you specify the origin (lower left corner) of an individual plot on the plotting window. The coordinates are screen coordinates -- i.e. fraction of the total plotting window.</p>
<p>The size option lets you adjust the size and aspect ratio of the plot, as an absolute fraction of the plot window size. You feed in fractional ratios, as in &quot;size=&gt;[$xfrac, $yfrac]&quot;. You can also feed in some keywords to adjust the aspect ratio of the plot. The size option overrides any autoscaling that is done by the auto-layout in multiplot mode, so use with caution -- particularly if you are multiplotting. You can use &quot;size&quot; to adjust the aspect ratio of a plot, but this is deprecated in favor of the pseudo-option &quot;justify&quot;.</p>
<p>&quot;justify&quot; sets the scientific aspect ratio of a 2-D plot. Unity yields a plot with a square scientific aspect ratio. Larger numbers yield taller plots.</p>
<p>&quot;clip&quot; controls the border between the plotted data and the border of the plot. There are three clip types supported: points, one, and two. You can set them independently by passing in booleans with their names: &quot;clip=&gt;[points=&gt;1,two=&gt;0]&quot;.</p> <h3>POs for Color: colorbox, palette, clut, pseudocolor, pc, perceptual, pcp</h3>
<p>Color plots are supported via RGB and pseudocolor. Plots that use pseudcolor or grayscale can have a &quot;color box&quot; that shows the photometric meaning of the color.</p>
<p>The colorbox generally appears when necessary but can be controlled manually with the &quot;colorbox&quot; option. &quot;colorbox&quot; accepts a scalar boolean value indicating whether or no to draw a color box, or an array ref containing additional options. The options are all, well, optional but must appear in the order given:</p>
<dl> 
<dt>( vertical | horizontal ) - indicates direction of the gradient in the box</dt> 
 
<dt>( default | user ) - indicates user origin and size</dt> 
<dd>If you specify &quot;default&quot; the colorbox will be placed on the right-hand side of the plot; if you specify &quot;user&quot;, you give the location and size in subsequent arguments:  <pre> colorbox =&gt; [ 'user', 'origin'=&gt;&quot;$x,$y&quot;, 'size' =&gt; &quot;$x,$y&quot; ]
    </pre> </dd> 
<dt>( front | back ) - draws the colorbox before or after the plot</dt> 
 
<dt>( noborder | bdefault | border &lt;line style&gt; ) - specify border</dt> 
<dd>The line style is a numeric type as described in the gnuplot manual.</dd>
</dl>
<p>The &quot;palette&quot; option offers many arguments that are not fully documented in this version but are explained in the gnuplot manual. It offers complete control over the pseudocolor mapping function.</p>
<p>For simple color maps, &quot;clut&quot; gives access to a set of named color maps. (from &quot;Color Look Up Table&quot;). A few existing color maps are: &quot;default&quot;, &quot;gray&quot;, &quot;sepia&quot;, &quot;ocean&quot;, &quot;rainbow&quot;, &quot;heat1&quot;, &quot;heat2&quot;, and &quot;wheel&quot;. To see a complete list, specify an invalid table, e.g. &quot;clut=&gt;'xxx'&quot;. &quot;clut&quot; is maintained but is superseded by &quot;pc&quot; and &quot;pcp&quot; (below), which give access to a better variety of color tables, and have better support for scientific images.</p>
<p>&quot;pseudocolor&quot; (synonym &quot;pc&quot;) gives access to the color tables built in to the &quot;PDL::Transform::Color&quot; package, if that package is available. It takes either a color table name or an array ref which is a collection of arguments that get sent to the &quot;PDL::Transform::Color::t_pc&quot; transform definition method. Sending the empty string or undef will generate a list of allowable color table names. Many of the color tables are &quot;photometric&quot; and will render photometric data correctly without gamma correction.</p>
<p>&quot;perceptual&quot; (synonym &quot;pcp&quot;) gives the same access to &quot;PDL::Transform::Color&quot; as does &quot;pseudocolor&quot;, but the &quot;equal-perceptual-difference&quot; scaling is used -- i.e. input values are gamma-corrected by the module so that uniform shifts in numeric value yield approximately uniform perceptual shifts.</p>
<p>If you use &quot;pseudocolor&quot; or &quot;perceptual&quot;, and if &quot;PDL::Transform::Color&quot; can be loaded, then the external module is used to define a custom Gnuplot palette by linear interpolation across 256 values. That palette is then used to translate your monochrome data to a color image. The Gnuplot output is assumed to be sRGB. This is probably OK for most output devices.</p> <h3>POs for 3D: trid, view, pm3d, hidden3d, dgrid3d, surface, xyplane, mapping</h3>
<p>If &quot;trid&quot; or its synonym &quot;3d&quot; is true, Gnuplot renders a 3-D plot. This changes the default tuple size from 2 to 3. This option is used to switch between the Gnuplot &quot;plot&quot; and &quot;splot&quot; command, but it is tracked with persistent state just as any other option.</p>
<p>The &quot;view&quot; option controls the viewpoint of the 3-D plot. It takes a list of numbers: &quot;view=&gt;[$rot_x, $rot_z, $scale, $scale_z]&quot;. After each number, you can omit the subsequent ones. Alternatively, &quot;view=&gt;['map']&quot; represents the drawing as a map (e.g. for contour plots) and &quot;view=&gt;[equal=&gt;'xy']&quot; forces equal length scales on the X and Y axes regardless of perspective, while &quot;view=&gt;[equal=&gt;'xyz']&quot; sets equal length scales on all three axes.</p>
<p>The &quot;pm3d&quot; option accepts several parameters to control the pm3d plot style, which is a palette-mapped 3d surface. They are not documented here in this version of the module but are explained in the gnuplot manual.</p>
<p>&quot;hidden3d&quot; accepts a list of parameters to control how hidden surfaces are plotted (or not) in 3D. It accepts a boolean argument indicating whether to hide &quot;hidden&quot; surfaces and lines; or an array ref containing parameters that control how hidden surfaces and lines are handled. For details see the gnuplot manual.</p>
<p>&quot;xyplane&quot; sets the location of that plane (which is drawn) relative to the rest of the plot in 3-space. It takes a single string: &quot;at&quot; or &quot;relative&quot;, and a number. &quot;xyplane=&gt;[at=&gt;$z]&quot; places the XY plane at the stated Z value (in scientific units) on the plot. &quot;xyplane=&gt;[relative=&gt;$frac]&quot; places the XY plane $frac times the length of the scaled Z axis *below* the Z axis (i.e. 0 places it at the bottom of the plotted Z axis; and -1 places it at the top of the plotted Z axis).</p>
<p>&quot;mapping&quot; takes a single string: &quot;cartesian&quot;, &quot;spherical&quot;, or &quot;cylindrical&quot;. It determines the interpretation of data coordinates in 3-space. (Compare to the &quot;polar&quot; option in 2-D).</p> <h3>POs for Contour plots - contour, cntrparam</h3>
<p>Contour plots are only implemented in 3D. To make a normal 2D contour plot, use 3-D mode, but set the view to &quot;map&quot; - which projects the 3-D plot onto its 2-D XY plane. (This is convoluted, for sure -- future versions of this module may have a cleaner way to do it).</p>
<p>&quot;contour&quot; enables contour drawing on surfaces in 3D. It takes a single string, which should be &quot;base&quot;, &quot;surface&quot;, or &quot;both&quot;.</p>
<p>&quot;cntrparam&quot; manages how contours are generated and smoothed. It accepts an array ref with a collection of Gnuplot parameters that are issued one per line; refer to the Gnuplot manual for how to operate it.</p> <h3>POs for Polar plots - polar, angles, mapping</h3>
<p>You can make 2-D polar plots by setting &quot;polar&quot; to a true value. The ordinate is then plotted as angle, and the abscissa is radius on the plot. The ordinate can be in either radians or degrees, depending on the &quot;angles&quot; parameter</p>
<p>&quot;angles&quot; takes either &quot;degrees&quot; or &quot;radians&quot; (default is radians).</p>
<p>&quot;mapping&quot; is used to set 3-D polar plots, either cylindrical or spherical (see the section on 3-D plotting, above).</p> <h3>POs for Markup - label, arrow, object</h3>
<p>You specify plot markup in advance of the plot command, with plot options (or add it later with the &quot;replot&quot; method). The options give you access to a collection of (separately) numbered descriptions that are accumulated into the plot object. To add a markup object to the next plot, supply the appropriate options as an array ref or as a single string. To specify all markup objects at once, supply the appropriate options for all of them as a nested list-of-lists.</p>
<p>To modify an object, you can specify it by number, either by appending the number to the plot option name (e.g. &quot;arrow3&quot;) or by supplying it as the first element of the option list for that object.</p>
<p>To remove all objects of a given type, supply undef (e.g. &quot;arrow=&gt;undef&quot;).</p>
<p>For example, to place two labels, use the plot option:</p>

<pre> label =&gt; [[&quot;Upper left&quot;,at=&gt;&quot;10,10&quot;],[&quot;lower right&quot;,at=&gt;&quot;20,5&quot;]];
</pre>
<p>To add a label to an existing plot object, if you don't care about what index number it gets, do this:</p>

<pre> $w-&gt;options( label=&gt;[&quot;my new label&quot;,at=&gt;[10,20]] );
</pre>
<p>If you do care what index number it gets (or want to replace an existing label), do this:</p>

<pre> $w-&gt;options( label=&gt;[$n, &quot;my replacement label&quot;, at=&gt;&quot;10,20&quot;] );
</pre>
<p>where $w is a Gnuplot object and $n contains the label number you care about.</p>
<p><i>label - add a text label to the plot.</i></p>
<p>The &quot;label&quot; option allows adding small bits of text at arbitrary locations on the plot.</p>
<p>Each label specifier array ref accepts the following suboptions, in order. All of them are optional -- if no options other than the index tag are given, then any existing label with that index is deleted.</p>
<p>For examples, please refer to the Gnuplot 4.4 manual, p. 117.</p>
<dl> 
<dt>&lt;tag&gt; - optional index number (integer)</dt> 
 
<dt>&lt;label text&gt; - text to place on the plot.</dt> 
<dd>You may supply double-quotes inside the string, but it is not necessary in most cases (only if the string contains just an integer and you are not specifying a &lt;tag&gt;.</dd> 
<dt>at &lt;position&gt; - where to place the text (sci. coordinates)</dt> 
<dd>The &lt;position&gt; should be a string containing a gnuplot position specifier. At its simplest, the position is just two numbers separated by a comma, as in &quot;label2=&gt;[&quot;foo&quot;,at=&gt;&quot;5,3&quot;]&quot;, to specify (X,Y) location on the plot in scientific coordinates. Each number can be preceded by a coordinate system specifier; see the Gnuplot 4.4 manual (page 20) for details.</dd> 
<dt>( left | center | right ) - text placement rel. to position</dt> 
 
<dt>rotate [ by &lt;degrees&gt; ] - text rotation</dt> 
<dd>If &quot;rotate&quot; appears in the list alone, then the label is rotated 90 degrees CCW (bottom-to-top instead of left-to-right). The following &quot;by&quot; clause is optional.</dd> 
<dt>font &quot;&lt;name&gt;,&lt;size&gt;&quot; - font specifier</dt> 
<dd>The &lt;name&gt;,&lt;size&gt; must be double quoted in the string (this may be fixed in a future version), as in  <pre> label3=&gt;[&quot;foo&quot;,at=&gt;&quot;3,4&quot;,font=&gt;'&quot;Helvetica,18&quot;']
    </pre> </dd> 
<dt>noenhanced - turn off gnuplot enhanced text processing (if enabled)</dt> 
 
<dt>( front | back ) - rendering order (last or first)</dt> 
 
<dt>textcolor &lt;colorspec&gt;</dt> 
 
<dt>(point &lt;pointstyle&gt; | nopoint ) - control whether the exact position is marked</dt> 
 
<dt>offset &lt;offset&gt; - offfset from position (in points).</dt> 

</dl>
<p><i>arrow - place an arrow or callout line on the plot</i></p>
<p>Works similarly to the &quot;label&quot; option, but with an arrow instead of text.</p>
<p>The arguments, all of which are optional but which must be given in the order listed, are:</p>
<dl> 
<dt>from &lt;position&gt; - start of arrow line</dt> 
<dd>The &lt;position&gt; should be a string containing a gnuplot position specifier. At its simplest, the position is just two numbers separated by a comma, as in &quot;arrow2=&gt;[&quot;foo&quot;,at=&gt;&quot;5,3&quot;]&quot;, to specify (X,Y) location on the plot in scientific coordinates. Each number can be preceded by a coordinate system specifier; see the Gnuplot 4.4 manual (page 20) for details.</dd> 
<dt>( to | rto ) &lt;position&gt; - end of arrow line</dt> 
<dd>These work like &quot;from&quot;. For absolute placement, use &quot;to&quot;. For placement relative to the &quot;from&quot; position, use &quot;rto&quot;.</dd> 
<dt>(arrowstyle | as) &lt;arrow_style&gt;</dt> 
<dd>This specifies that the arrow be drawn in a particular predeclared numerical style. If you give this parameter, you should omit all the following ones.</dd> 
<dt>( nohead | head | backhead | heads ) - specify arrowhead placement</dt> 
 
<dt>size &lt;length&gt;,&lt;angle&gt;,&lt;backangle&gt; - specify arrowhead geometry</dt> 
 
<dt>( filled | empty | nofilled ) - specify arrowhead fill</dt> 
 
<dt>( front | back ) - specify drawing order ( last | first )</dt> 
 
<dt>linestyle &lt;line_style&gt; - specify a numeric linestyle</dt> 
 
<dt>linetype &lt;line_type&gt; - specify numeric line type</dt> 
 
<dt>linewidth &lt;line_width&gt; - multiplier on the width of the line</dt> 

</dl>
<p><i>object - place a shape on the graph</i></p>
<p>&quot;object&quot;s are rectangles, ellipses, circles, or polygons that can be placed arbitrarily on the plotting plane.</p>
<p>The arguments, all of which are optional but which must be given in the order listed, are:</p>
<dl> 
<dt>&lt;object-type&gt; &lt;object-properties&gt; - type name of the shape and its type-specific properties</dt> 
<dd>The &lt;object-type&gt; is one of four words: &quot;rectangle&quot;, &quot;ellipse&quot;, &quot;circle&quot;, or &quot;polygon&quot;. <p>You can specify a rectangle with &quot;from=&gt;$pos1, [r]to=&gt;$pos2&quot;, with &quot;center=&gt;$pos1, size=&gt;&quot;$w,$h&quot;&quot;, or with &quot;at=&gt;$pos1,size=&gt;&quot;$w,$h&quot;&quot;.</p> <p>You can specify an ellipse with &quot;at=&gt;$pos, size=&gt;&quot;$w,$h&quot;&quot; or &quot;center=&gt;$pos, size=&gt;&quot;$w,$h&quot;&quot;, followed by &quot;angle=&gt;$a&quot;.</p> <p>You can specify a circle with &quot;at=&gt;$pos,&quot; or &quot;center=&gt;$pos,&quot;, followed by &quot;size=&gt;$radius&quot; and (optionally) &quot;arc=&gt;&quot;[$begin:$end]&quot;&quot;.</p> <p>You can specify a polygon with &quot;from=&gt;$pos1,to=&gt;$pos2,to=&gt;$pos3,...to=&gt;$posn&quot; or with &quot;from=&gt;$pos1,rto=&gt;$diff1,rto=&gt;$diff2,...rto=&gt;$diffn&quot;.</p> </dd> 
<dt>( front | back | behind ) - draw the object last | first | really-first.</dt> 
 
<dt>fc &lt;colorspec&gt; - specify fill color</dt> 
 
<dt>fs &lt;fillstyle&gt; - specify fill style</dt> 
 
<dt>lw &lt;width&gt; - multiplier on line width</dt> 

</dl> <h3>POs for appearance tweaks - bars, boxwidth, isosamples, pointsize, style</h3>
<p><b>&quot;bars&quot;</b><b></b> sets the width and behavior of the tick marks at the ends of error bars. It takes a list containing at most two elements, both of which are optional:</p>
<ul> <li>A width specifier, which should be a numeric size multiplier times the usual width (which is about one character width in the default font size), or the word &quot;fullwidth&quot; to make the ticks the same width as their associated boxes in boxplots and histograms.</li> <li>the word &quot;front&quot; or &quot;back&quot; to indicate drawing order in plots that might contain filled rectangles (e.g. boxes, candlesticks, or histograms).</li>
</ul>
<p>If you pass in the undefined value you get no ticks on errorbars; if you pass in the empty array ref you get default ticks.</p>
<p><b>&quot;boxwidth&quot;</b><b></b> sets the width of drawn boxes in boxplots, candlesticks, and histograms. It takes a list containing at most two elements:</p>
<ul> <li>a numeric width</li> <li>one of the words &quot;absolute&quot; or &quot;relative&quot;.</li>
</ul>
<p>Unless you set &quot;relative&quot;, the numeric width sets the width of boxes in X-axis scientific units (on log scales, this is measured at x=1 and the same width is used throughout the plot plane). If &quot;relative&quot; is included, the numeric width is taken to be a multiplier on the default width.</p>
<p><b>&quot;isosamples&quot;</b><b></b> sets isoline density for plotting functions as surfaces. You supply one or two numbers. The first is the number of iso-u lines and the second is the number of iso-v lines. If you only specify one, then the two are taken to be the same. From the gnuplot manual: &quot;An isoline is a curve parameterized by one of the surface parameters while the other surface parameter is fixed. Isolines provide a simple means to display a surface. By fixing the u parameter of surface s(u,v), the iso-u lines of the form c(v) = s(u0,v) are produced, and by fixing the v parameter, the iso-v lines of the form c(u)=s(u,v0) are produced&quot;.</p>
<p><b>&quot;pointsize&quot;</b><b></b> accepts a single number and scales the size of points used in plots.</p>
<p><b>&quot;style&quot;</b><b></b> provides a great deal of customization for individual plot styles. It is not (yet) fully parsed by PDL::Graphics::Gnuplot; please refer to the Gnuplot manual for details (it is pp. 145ff in the Gnuplot 4.6.1 manual). &quot;style&quot; accepts a hash ref whose keys are plot styles (such as you would feed to the &quot;with&quot; curve option), and whose values are array refs containing keywords and other parameters to modify how each plot style should be displayed.</p> <h3>POs for locale/internationalization - locale, decimalsign</h3>
<p>&quot;locale&quot; is used to control date stamp creation. See the gnuplot manual.</p>
<p>&quot;decimalsign&quot; accepts a character to use in lieu of a &quot;.&quot; for the decimalsign. (e.g. in European countries use &quot;decimalsign=&gt;','&quot;).</p>
<p>&quot;globalwith&quot; is used as a default plot style if no valid 'with' curve option is present for a given curve.</p>
<p>If set to a nonzero value, &quot;timestamp&quot; causes a time stamp to be placed on the side of the plot, e.g. for keeping track of drafts.</p>
<p>&quot;zero&quot; sets the approximation threshold for zero values within gnuplot. Its default is 1e-8.</p>
<p>&quot;fontpath&quot; sets a font search path for gnuplot. It accepts a collection of file names as an array ref.</p> <h3>POs for advanced Gnuplot tweaks: topcmds, extracmds, bottomcmds, binary, dump, tee</h3>
<p>Plotting is carried out by sending a collection of commands to an underlying gnuplot process. In general, the plot options cause &quot;set&quot; commands to be sent, configuring gnuplot to make the plot; these are followed by a &quot;plot&quot; or &quot;splot&quot; command and by any cleanup that is necessary to keep gnuplot in a known state.</p>
<p>Provisions exist for sending commands directly to Gnuplot as part of a plot. You can send commands at the top of the configuration but just under the initial &quot;set terminal&quot; and &quot;set output&quot; commands (with the &quot;topcmds&quot; option), at the bottom of the configuration and just before the &quot;plot&quot; command (with the &quot;extracmds&quot; option), or after the plot command (with the &quot;bottomcmds&quot; option). Each of these plot options takes an array ref, each element of which should be one command line for gnuplot.</p>
<p>Most plotting is done with binary data transfer to Gnuplot; however, due to some bugs in Gnuplot binary handling, certain types of plot data are sent in ASCII. In particular, time series and label data require transmission in ASCII (as of Gnuplot 4.4). You can force ASCII transmission of all but image data by explicitly setting the &quot;binary=&gt;0&quot; option.</p>
<p>&quot;dump&quot; is used for debugging. If true, it writes out the gnuplot commands to STDOUT <i>instead</i> of writing to a gnuplot process. Useful to see what commands would be sent to gnuplot. This is a dry run. Note that if the 'binary' option is given (see below), then this dump will contain binary data. If this binary data should be suppressed from the dump, set &quot;dump =&gt; 'nobinary'&quot;.</p>
<p>&quot;tee&quot; is used for debugging. If true, writes out the gnuplot commands to STDERR <i>in addition</i> to writing to a gnuplot process. This is <i>not</i> a dry run: data is sent to gnuplot <i>and</i> to the log. Useful for debugging I/O issues. Note that if the 'binary' option is given (see below), then this log will contain binary data. If this binary data should be suppressed from the log, set tee =&gt; 'nobinary'.</p> <h2>CURVE OPTIONS</h2>
<p>The curve options describe details of specific curves within a plot. They are in a hash, whose keys are as follows:</p>
<dl> 
<dt>legend</dt> 
<dd>Specifies the legend label for this curve</dd> 
<dt>axes</dt> 
<dd>Lets you specify which X and/or Y axes to plot on. Gnuplot supports a main and alternate X and Y axis. You specify them as a packed string with the x and y axes indicated: for example, &quot;x1y1&quot; to plot on the main axes, or &quot;x1y2&quot; to plot using an alternate Y axis (normally gridded on the right side of the plot).</dd> 
<dt>with</dt> 
<dd>Specifies the plot style for this curve. The value is passed to gnuplot using its 'with' keyword, so valid values are whatever gnuplot supports. See above (&quot;Plot styles supported&quot;) for a list of supported curve styles. <p>The following curve options in this list modify the plot style further. Not all of them are applicable to all plot styles -- for example, it makes no sense to specify a fill style for &quot;with=&gt;lines&quot;.</p> <p>For historical reasons, you can supply the with modifier curve options as a single string in the &quot;with&quot; curve option. That usage is deprecated and will disappear in a future version of PDL::Graphics::Gnuplot.</p> </dd> 
<dt>linetype (abbrev 'lt')</dt> 
<dd>This is a numeric selector from the default collection of line styles. It includes automagic selection of dash style, color, and width from the default set of linetypes for your current output terminal.</dd> 
<dt>dashtype (abbrev 'dt')</dt> 
<dd>This is can be either a numeric type selector (0 for no dashes) or an ARRAY ref containing a list of up to 5 pairs of (dash length, space length). The &quot;dashtype&quot; curve option is only supported for Gnuplot versions 5.0 and above. <p>If you don't specify a &quot;dashtype&quot; curve option, the default behavior matches the behavior of earlier gnuplots: many terminals support a &quot;dashed&quot; terminal/output option, and if you have set that option (with the constructor or with the &quot;output&quot; method) then lines are uniquely dashed by default. To make a single curve solid, specify &quot;dt=&gt;0&quot; as a curve option for it; or to make all curves solid, use the constructor or the &quot;output&quot; method to set the terminal option &quot;dashed=&gt;0&quot;.</p> <p>If your gnuplot is older than v5.0, the dashtype curve option is ignored (and causes a warning to be emitted).</p> </dd> 
<dt>linestyle (abbrev 'ls')</dt> 
<dd>This works exactly like &quot;linetype&quot; above, except that you can modify individual line styles by setting the &quot;style line &lt;num&gt;&quot; plot option. That is handy for a custom style you might use across several curves either a single plot or several plots.</dd> 
<dt>linewidth (abbrev 'lw')</dt> 
<dd>This is a numeric multiplier on the usual default line width in your current terminal.</dd> 
<dt>linecolor (abbrev 'lc')</dt> 
<dd>This is a color specifier for the color of the line. See &quot;Color specification&quot;. You can feed in a standard color name (they're listed in the package-global variable @PDL::Graphics::Gnuplot::colornames), a small integer to index the standard linetype colors, the word &quot;variable&quot; to indicate that the line color is a standard linetype color to be drawn from an additional column of data, a string of the form #RRGGBB, where the # is literal and the RR, GG, and BB are hexadecimal bytes, the words &quot;rgbcolor variable&quot; to specify an additional column of data containing 24-bit packed integers with RGB color values, &quot;[palette=&gt;'frac',&lt;val&gt;]&quot; to specify a single fractional position (scaled 0-1) in the current palette, or &quot;[palette=&gt;'cb',&lt;val&gt;]&quot; to specify a single value in the scaled cbrange. <p>There is no &quot;linecolor=&gt;[palette=&gt;variable]&quot; due to Gnuplot's non-orthogonal syntax. To draw line color from the palette, via an additional data column, see the separate &quot;palette&quot; curve option (below).</p> </dd> 
<dt>textcolor (abbrev 'tc')</dt> 
<dd>For plot styles like &quot;labels&quot; that specify text, this sets the color of the text. It has the same format as &quot;linecolor&quot; (above).</dd> 
<dt>pointtype (abbrev 'pt')</dt> 
<dd>Selects a point glyph shape from the built-in list for your terminal, for plots that render points as small glyphs (like &quot;points&quot; and &quot;linespoints&quot;).</dd> 
<dt>pointsize (abbrev 'ps')</dt> 
<dd>Selects a fractional size for point glyphs, relative to the default size on your terminal, for plots that render points as small glyphs.</dd> 
<dt>fillcolor (abbrev 'fc')</dt> 
<dd>Fills an area plot like &quot;filledcurves&quot; with a color. It has the same format as &quot;linecolor&quot;. This will fill the whole plot with the same color. To fill above a threshold or below a threshold, you need to use &quot;above&quot; and &quot;below&quot; options. <p>An example to plot data in a single function call is below:</p>  <pre>    plot({ with =&gt; 'filledcurves', fillcolor =&gt; 'green', above =&gt; 'y=0' },
        x, y,
        { with =&gt; 'filledcurves', fillcolor =&gt; 'red', below =&gt; 'y=0' },
        x, y);
    </pre> </dd> 
<dt>below</dt> 
<dd>This is used for &quot;filledcurves&quot; to set a &quot;fillcolor&quot; below a threshold. You can set the value like &quot;y=0&quot; if you want to color below the Y-axis value of 0.</dd> 
<dt>above</dt> 
<dd>This is used for &quot;filledcurves&quot; to set a &quot;fillcolor&quot; above a threshold. You can set the value like &quot;y=0&quot; if you want to color above the Y-axis value of 0.</dd> 
<dt>fillstyle (abbrev 'fs')</dt> 
<dd>Specify the way that filled regions should be colored, in plots that have fillable areas (like &quot;boxes&quot;). Unlike &quot;linestyle&quot; above, &quot;fillstyle&quot; accepts a full specification rather than an index into a set of predefined styles. You can feed in: 'empty' for no fill; 'transparent solid &lt;density&gt;' for a solid fill with optional &lt;density&gt; from 0.0 to 1.0 (default 1.0); 'transparent pattern &lt;n&gt;' for a pattern fill--plotting multiple datasets causes the pattern to cycle through all available pattern types, starting from pattern &lt;n&gt; (be aware that the default &lt;n&gt;=0 may be equivalent to 'empty'); The 'transparent' portions of the strings are optional, and are only effective on terminals that support transparency. Be aware that the quality of the visual output may depend on terminal type and rendering software. <p>Any of those fill style specification strings can have a border specification string appended to it. To specify a border, append 'border', and then optionally either 'lt=&gt;&lt;type&gt;' or 'lc=&gt;&lt;colorspec&gt;' to the string. To specify no border, append 'noborder'.</p> </dd> 
<dt>nohidden3d</dt> 
<dd>If you are making a 3D plot and have used the plot option &quot;hidden3d&quot; to get hidden line removal, you can override that for a particular curve by setting the &quot;nohidden3d&quot; option to a true value. Only the single curve with &quot;nohidden3d&quot; set will have its hidden points rendered.</dd> 
<dt>nocontours</dt> 
<dd>If you are making a contour 3D plot, you can inhibit rendering of contours for a particular curve by setting &quot;nocontours&quot; to a true value.</dd> 
<dt>nosurface</dt> 
<dd>If you are making a surface 3D plot, you can inhibit rendering of the surface associated with a particular curve, by setting &quot;nosurface&quot; to a true value.</dd> 
<dt>palette</dt> 
<dd>Setting &quot;palette =&gt; 1&quot; causes line color to be drawn from an additional column in the data tuple. This column is always the very last column in the tuple, in case of conflict (e.g. if you set both &quot;pointsize=&gt;variable&quot; and &quot;palette=&gt;1&quot;, then the palette column is the last column and the pointsize column is second-to-last).</dd> 
<dt>tuplesize</dt> 
<dd>Specifies how many values represent each data point. Normally you don't need to set this as individual &quot;with&quot; styles implicitly set a tuple size (which is automatically extended if you specify additional modifiers such as &quot;palette&quot; that require more data); this option lets you override PDL::Graphics::Gnuplot's parsing in case of irregularity.</dd> 
<dt>cdims</dt> 
<dd>Specifies the dimensions of of each column in this curve's tuple. It must be 0, 1, or 2. Normally you don't need to set this for most plots; the main use is to specify that a 2-D data PDL is to be interpreted as a collection of 1-D columns rather than a single 2-D grid (which would be the default in a 3-D plot). For example:  <pre>    $w=gpwin();
    $r2 = rvals(21,21)**2;
    $w-&gt;plot3d( wi=&gt;'lines', xvals($r2), yvals($r2), $r2 );
    </pre> <p>will produce a grid of values on a paraboloid. To instead plot a collection of lines using the threaded syntax, try</p>  <pre>    $w-&gt;plot3d( wi=&gt;'lines', cd=&gt;1, xvals($r2), yvals($r2), $r2 );
    </pre> <p>which will plot 21 separate curves in a threaded manner.</p> </dd> 
<dt>resample</dt> 
<dd>For &quot;with=&gt;'fits'&quot;. See &quot;Images&quot;.</dd>
</dl> <h2>RECIPES</h2>
<p>Most of these come directly from Gnuplot commands. See the Gnuplot docs for details.</p> <h3>2D plotting</h3>
<p>If we're plotting an ndarray $y of y-values to be plotted sequentially (implicit domain), all you need is</p>

<pre>  gplot($y);
</pre>
<p>If we also have a corresponding $x domain, we can plot $y vs. $x with</p>

<pre>  gplot($x, $y);
</pre>
<p><i>Simple style control</i></p>
<p>To change line thickness:</p>

<pre>  gplot(with =&gt; 'lines',linewidth=&gt;4, $x, $y);
  gplot(with =&gt; 'lines', lw=&gt;4, $x, $y);
</pre>
<p>To change point size and point type:</p>

<pre>  gplot(with =&gt; 'points',pointtype=&gt;8, $x, $y);
  gplot(with =&gt; 'points',pt=&gt;8, $x, $y);
</pre>
<p><i>Errorbars</i></p>
<p>To plot errorbars that show $y +- 1, plotted with an implicit domain</p>

<pre>  gplot(with =&gt; 'yerrorbars', $y, $y-&gt;ones);
</pre>
<p>Same with an explicit $x domain:</p>

<pre>  gplot(with =&gt; 'yerrorbars', $x, $y, $y-&gt;ones);
</pre>
<p>Symmetric errorbars on both x and y. $x +- 1, $y +- 2:</p>

<pre>  gplot(with =&gt; 'xyerrorbars', $x, $y, $x-&gt;ones, 2*$y-&gt;ones);
</pre>
<p>To plot asymmetric errorbars that show the range $y-1 to $y+2 (note that here you must specify the actual errorbar-end positions, NOT just their deviations from the center; this is how Gnuplot does it)</p>

<pre>  gplot(with =&gt; 'yerrorbars', $y, $y - $y-&gt;ones, $y + 2*$y-&gt;ones);
</pre>
<p><i>More multi-value styles</i></p>
<p>Plotting with variable-size circles (size given in plot units, requires Gnuplot &gt;= 4.4)</p>

<pre>  gplot(with =&gt; 'circles', $x, $y, $radii);
</pre>
<p>Plotting with a variably-sized arbitrary point type (size given in multiples of the &quot;default&quot; point size)</p>

<pre>  gplot(with =&gt; 'points', pointtype=&gt;7, pointsize=&gt;'variable',
        $x, $y, $sizes);
</pre>
<p>Color-coded points</p>

<pre>  gplot(with =&gt; 'points', palette=&gt;1,
        $x, $y, $colors);
</pre>
<p>Variable-size AND color-coded circles. A Gnuplot (4.4.0) bug make it necessary to specify the color range here</p>

<pre>  gplot(cbmin =&gt; $mincolor, cbmax =&gt; $maxcolor,
        with =&gt; 'circles', palette=&gt;1,
        $x, $y, $radii, $colors);
</pre> <h3>3D plotting</h3>
<p>General style control works identically for 3D plots as in 2D plots.</p>
<p>To plot a set of 3d points, with a square aspect ratio (squareness requires Gnuplot &gt;= 4.4):</p>

<pre>  splot(square =&gt; 1, $x, $y, $z);
</pre>
<p>If $xy is a 2D ndarray, we can plot it as a height map on an implicit domain</p>

<pre>  splot($xy);
</pre>
<p>Complicated 3D plot with fancy styling:</p>

<pre>  my $pi    = 3.14159;
  my $theta = zeros(200)-&gt;xlinvals(0, 6*$pi);
  my $z     = zeros(200)-&gt;xlinvals(0, 5);
  splot(title =&gt; 'double helix',
        { with =&gt; 'linespoints',
          pointsize=&gt;'variable',
          pointtype=&gt;7,
          palette=&gt;1,
          legend =&gt; 'spiral 1' },
        { legend =&gt; 'spiral 2' },
        # 2 sets of x, 2 sets of y, single z
        PDL::cat( cos($theta), -cos($theta)),
        PDL::cat( sin($theta), -sin($theta)),
        $z,
        # pointsize, color
        0.5 + abs(cos($theta)), sin(2*$theta) );
</pre>
<p>3D plots can be plotted as a heat map.</p>

<pre>  splot( extracmds =&gt; 'set view 0,0',
         with =&gt; 'image',
         $xy );
</pre> <h3>Hardcopies</h3>
<p>To send any plot to a file, instead of to the screen, one can simply do</p>

<pre>  gplot(hardcopy =&gt; 'output.pdf',
        $x, $y);
</pre>
<p>The &quot;hardcopy&quot; option is a shorthand for the &quot;terminal&quot; and &quot;output&quot; options. The output device is chosen from the file name suffix.</p>
<p>If you want more (any) control over the output options (e.g. page size, font, etc.) then you can specify the output device using the &quot;output&quot; method or the constructor itself -- or the corresponding plot options in the non-object mode. For example, to generate a PDF of a particular size with a particular font size for the text, one can do</p>

<pre>  gplot(terminal =&gt; 'pdfcairo solid color font &quot;,10&quot; size 11in,8.5in',
        output   =&gt; 'output.pdf',
        $x, $y);
</pre>
<p>This command is equivalent to the &quot;hardcopy&quot; shorthand used previously, but the fonts and sizes can be changed.</p>
<p>Using the object oriented mode, you could instead say:</p>

<pre>  $w = gpwin();
  $w-&gt;plot( $x, $y );
  $w-&gt;output( pdfcairo, solid=&gt;1, color=&gt;1,font=&gt;',10',size=&gt;[11,8.5,'in'] );
  $w-&gt;replot();
  $w-&gt;close();
</pre>
<p>Many hardcopy output terminals (such as &quot;pdf&quot; and &quot;svg&quot;) will not dump their plot to the file unless the file is explicitly closed with a change of output device or a call to &quot;reset&quot;, &quot;restart&quot;, or &quot;close&quot;. This is because those devices support multipage output and also require an end-of-file marker to close the file.</p> <h2>Plotting examples</h2> <h3>A simple example</h3>
<pre>   my $win = gpwin('x11');
   $win-&gt;plot( sin(xvals(45)) * 3.14159/10 );
</pre>
<p>Here we just plot a simple function. The default plot style is a line. Line plots take a 2-tuple (X and Y values). Since we have supplied only one element, plot() understands it to be the Y value (abscissa) of the plot, and supplies value indices as X values -- so we get a plot of just over 2 cycles of the sine wave over an X range across X values from 0 to 44.</p> <h3>A not-so-simple example</h3>
<pre>   $win = gpwin('x11');
   $pi = 3.14159;
   $win-&gt;plot( {with =&gt; line}, xvals(10)**2, xvals(10),
               {with =&gt; circles}, 2 * xvals(50), 2 * sin(xvals(50) * $pi / 10), xvals(50)/20
    );
</pre>
<p>This plots sqrt(x) in an interesting way, and overplots some circles of varying size. The line plot accepts a 2-tuple, and we supply both X and Y. The circles plot accepts a 3-tuple: X, Y, and R.</p> <h3>A complicated example:</h3>
<pre>   $pi    = 3.14159;
   $theta = xvals(201) * 6 * $pi / 200;
   $z     = xvals(201) * 5 / 200;
   gplot( {trid =&gt; 1, title =&gt; 'double helix',cbr=&gt;[0,1]},
         {with =&gt; 'linespoints',
          pointsize=&gt;'variable',
          pointtype=&gt;2,
          palette=&gt;1,
          legend =&gt; ['spiral 1','spiral 2'],
          cdim=&gt;1},
         pdl( cos($theta), -cos($theta) ),       # x
         pdl( sin($theta), -sin($theta) ),       # y
         $z,                                     # z
         (0.5 + abs(cos($theta))),               # pointsize
         sin($theta/3),                          # color
         { with=&gt;'points',
           pointsize=&gt;'variable',
           pointtype=&gt;5,
           palette=&gt;0
         },
         zeroes(6),                         # x
         zeroes(6),                         # y
         xvals(6),                          # z
         xvals(6)+1                         # point size
   );
</pre>
<p>This is a 3d plot with variable size and color. There are 5 values in the tuple. The first 2 ndarrays have dimensions (N,2); all the other ndarrays have a single dimension. The &quot;cdim=&gt;1&quot; specifies that each column of data should be one-dimensional. Thus the PDL threading generates 2 distinct curves, with varying values for x,y and identical values for everything else. To label the curves differently, 2 different sets of curve options are given. Omitting the &quot;cdim&quot; curve option would yield a 201x2 grid with the &quot;linespoints&quot; plotstyle, rather than two separate curves.</p>
<p>In addition to the threaded pair of linespoints curves, there are six variable size points plotted as filled squares, as a secondary curve.</p>
<p>Plot options are passed in in two places: as a leading hash ref, and as a trailing hash ref. Any other hash elements or hash refs must be curve options.</p>
<p>Curves are delimited by non-data arguments. After the initial hash ref, curve options for the first curve (the threaded pair of spirals) are passed in as a second hash ref. The curve's data arguments are ended by the first non-data argument (the hash ref with the curve options for the second curve).</p> <h2>FUNCTIONS</h2> <h3>gpwin</h3>
<pre> use PDL::Graphics::Gnuplot;
 $w = gpwin( @options );
 $w-&gt;plot( @plot_args );
</pre>
<p>gpwin is the PDL::Graphics::Gnuplot exported constructor. It is exported by default and is a synonym for &quot;new PDL::Graphics::Gnuplot(...)&quot;. If given no arguments, it creates a plot object with the default terminal settings for your gnuplot. You can also give it the name of a Gnuplot terminal type (e.g. 'x11') and some terminal and output options (see &quot;output&quot;).</p> <h3>new</h3>
<pre>    $w = new PDL::Graphics::Gnuplot;
    $w-&gt;plot( @plot_args );
    #
    # Specify plot options alone
    $w = new PDL::Graphics::Gnuplot( {%plot_options} );
    #
    # Specify device and device options (and optional default plot options)
    $w = new PDL::Graphics::Gnuplot( device, %device_options, {%plot_options} );
    $w-&gt;plot( @plot_args );
</pre>
<p>Creates a PDL::Graphics::Gnuplot persistent plot object, and connects it to gnuplot.</p>
<p>For convenience, you can specify the output device and its options right here in the constructor. Because different gnuplot devices accept different options, you must specify a device if you want to specify any device configuration options (such as window size, output file, text mode, or default font).</p>
<p>If you don't specify a device type, then the Gnuplot default device for your system gets used. You can set that with an environment variable (check the Gnuplot documentation).</p>
<p>Gnuplot uses the word &quot;terminal&quot; for output devices; you can see a list of terminals supported by PDL::Graphics::Gnuplot by invoking PDL::Graphics::Gnuplot::terminfo() (for example in the perldl shell).</p>
<p>For convenience, you can provide default plot options here. If the last argument to new() is a trailing hash ref, it is treated as plot options.</p>
<p>After you have created an object, you can change its terminal/output device with the &quot;output&quot; method, which is useful for (e.g.) throwing up an interactive plot and then sending it to a hardcopy device. See &quot;output&quot; for a description of terminal options and how to format them.</p>
<p>Normally, the object connects to the command &quot;gnuplot&quot; in your path, using the &quot;Alien::Gnuplot&quot; module. If you need to specify a binary other than this default, check the &quot;Alien::Gnuplot&quot; documentation.</p>

<pre>  my $plot = PDL::Graphics::Gnuplot-&gt;new({title =&gt; 'Object-oriented plot'});
  $plot-&gt;plot( legend =&gt; 'curve', sequence(5) );
</pre> <h3>output</h3>
<pre>    $window-&gt;output( $device );
    $window-&gt;output( $device, %device_options );
    $window-&gt;output( $device, %device_options, {plot_options} );
    $window-&gt;output( %device_options, {plot_options} );
    $window-&gt;output( %device_options );
</pre>
<p>Sets the output device and options for a Gnuplot object. If you omit the $device name, then you get the gnuplot default device (generally &quot;x11&quot;, &quot;wxt&quot;, or &quot;aqua&quot;, depending on platform).</p>
<p>You can control the output device of a PDL::Graphics::Gnuplot object on the fly. That is useful, for example, to replot several versions of the same plot to different output devices (interactive and hardcopy).</p>
<p>Gnuplot interprets terminal options differently per device. PDL::Graphics::Gnuplot attempts to interpret some of the more common ones in a common way. In particular:</p>
<dl> 
<dt>size</dt> 
<dd>Most drivers support a &quot;size&quot; option to specify the size of the output plotting surface. The format is [$width, $height, $unit]; the trailing unit string is optional but recommended, since the default unit of length changes from device to device. <p>The unit string can be in, cm, mm, px, char, or pt. Pixels are taken to be 1 point in size (72 pixels per inch) and dimensions are computed accordingly. Characters are taken to be 12 point in size (6 per inch).</p> </dd> 
<dt>output</dt> 
<dd>This option actually sets the object's &quot;output&quot; option for most terminal devices; that changes the file to which the plot will be written. Some devices, notably X11 and Aqua, don't make proper use of &quot;output&quot;; for those devices, specifying &quot;output&quot; in the object constructor actually sets the appropriate terminal option (e.g. &quot;window&quot; in the X11 terminal). This is described as a &quot;plot option&quot; in the Gnuplot manual, but it is treated as a setup variable and parsed with the setup/terminal options here in the constructor. <p>If you don't specify an output device, plots will go to sequentially-numbered files of the form &quot;Plot-&lt;n&gt;.&lt;suf&gt;&quot; in your current working directory. In that case, PDL::Graphics::Gnuplot will report (on STDERR) where the plot ended up.</p> </dd> 
<dt>enhanced</dt> 
<dd>This is a flag that indicates whether to enable Gnuplot's enhanced text processing (e.g. for superscripts and subscripts). Set it to a false value for plain text, to a true value for enhanced text (which includes LaTeX-like markup for super/sub scripts and fonts).</dd> 
<dt>aa</dt> 
<dd>For certain pixel-grid terminals (currently only &quot;pncairo&quot; and &quot;png&quot;, as of v2.012), you can specify an antialiasing factor for the output. The output is rendered oversized by a factor of &quot;aa&quot;, then scaled down using &quot;PDL::Transform&quot;. Fixed font sized, line widths, and point sizes are autoscaled -- but you must handle variable ones explicitly. <p>Antialiasing is done in the gamma=2.2 approximation, to match the sRGB coding that most pixel image files use. (See PDL::Transform::Color for more information).</p> </dd>
</dl>
<p>For a brief description of the terminal options that any one device supports, you can run <b>PDL::Graphics::Gnuplot::terminfo()</b>.</p>
<p>As with plot options, terminal options can be abbreviated to the shortest unique string -- so (e.g.) &quot;size&quot; can generally be abbreviated &quot;si&quot; and &quot;monochrome&quot; can be abbreviated &quot;mono&quot; or &quot;mo&quot;.</p> <h3>close</h3>
<pre>  $w=gpwin();
  $w-&gt;plot(xvals(5));
  $w-&gt;close;
</pre>
<p>Close gnuplot process (actually just a synonym for restart)</p>
<p>Some of the gnuplot terminals (e.g. pdf) don't write out a file promptly. The close method closes the associated gnuplot subprocess, forcing the file to be written out. It is implemented as a simple restart operation.</p>
<p>The object preserves the plot state, so &quot;replot&quot; and similar methods still work with the new subprocess.</p> <h3>restart</h3>
<pre>    $w-&gt;restart();
    PDL::Graphics::Gnuplot::restart();
</pre>
<p>Restart the gnuplot backend for a plot object</p>
<p>Occasionally the gnuplot backend can get into an unknown state. &quot;restart&quot; kills the gnuplot backend and starts a new one, preserving state in the object. (i.e. &quot;replot&quot; and similar functions work even with the new subprocess).</p>
<p>Called with no arguments, &quot;restart&quot; applies to the global plot object.</p> <h3>reset</h3>
<pre>    $w-&gt;reset()
</pre>
<p>Clear state from the gnuplot backend</p>
<p>Clears all plot option state from the underlying object. All plot options except &quot;terminal&quot;, &quot;termoptions&quot;, &quot;output&quot;, and &quot;multiplot&quot; are cleared. This is similar to the &quot;reset&quot; command supported by gnuplot itself, and in fact it also causes a &quot;reset&quot; to be sent to gnuplot.</p> <h3>options</h3>
<pre>  $w = new PDL::Graphics::Gnuplot();
  $w-&gt;options( globalwith=&gt;'lines' );
  print %{$w-&gt;options()};
</pre>
<p>Set/get persistent plot options for a plot object</p>
<p>The options method parses plot options into a gnuplot object on a cumulative basis, and returns the resultant options hash.</p>
<p>If called as a sub rather than a method, <b>options()</b> changes the global gnuplot object.</p> <h3>plot_generate</h3>
<p>Called with the same arguments as &quot;plot&quot;, it returns the text that would be sent to Gnuplot. Exportable. Added in 2.025.</p> <h3>gplot</h3>
<p>Plot method exported by default (synonym for &quot;PDL::Graphics::Gnuplot::plot&quot;)</p> <h3>plot</h3>
<p>This is the main plotting routine in PDL::Graphics::Gnuplot.</p>
<p>Each plot() call creates a new plot from whole cloth, either creating or overwriting the output for that device.</p>
<p>If you want to add features to an existing plot, use &quot;replot&quot;.</p>
<p>plot() understands the PDL bad value mechanism. Bad values are omitted from the plot.</p>

<pre> $w=gpwin();
 $w-&gt;plot({temp_plot_options},                 # optional
      curve_options, data, data, ... ,      # curve_options are optional for the first plot
      curve_options, data, data, ... ,
       {temp_plot_options});
</pre>
<p>Most of the arguments are optional.</p>
<p>All of the extensive array of gnuplot plot styles are supported, including images and 3-D plots.</p>

<pre> use PDL::Graphics::Gnuplot qw(plot);
 my $x = sequence(101) - 50;
 plot($x**2);
</pre>
<p>See main POD for PDL::Graphics::Gnuplot for details.</p>
<p>You can pass plot options into plot as either a leading or trailing hash ref, or both. If you pass both, the trailing hash ref is parsed last and overrides the leading hash.</p>
<p>For debugging and curiosity purposes, the last plot command issued to gnuplot is maintained in a package global: $PDL::Graphics::Gnuplot::last_plotcmd, and also in each object as the {last_plotcmd} field.</p> <h3>replot</h3>
<p>Replot the last plot (possibly with new arguments).</p>
<p>&quot;replot&quot; is similar to gnuplot's &quot;replot&quot; command - it allows you to regenerate the last plot made with this object. You can change the plot by adding new elements to it, modifying options, or even (with the &quot;device&quot; method) changing the output device. &quot;replot&quot; takes the same arguments as &quot;plot&quot;.</p>
<p>If you give no arguments at all (or only a plot object) then the plot is simply redrawn. If you give plot arguments, they are added to the new plot exactly as if you'd included them in the original plot element list, and maintained for subsequent replots.</p>
<p>(Compare to 'markup').</p> <h3>markup</h3>
<p>Add ephemeral markup to the last plot.</p>
<p>&quot;markup&quot; works exactly the same as &quot;replot&quot;, except that any new arguments are not added to the replot list - so you can add temporary markup to a plot and regenerate the plot later without it.</p> <h3>plot3d</h3>
<p>Generate 3D plots. Synonym for &quot;plot(trid =&gt; 1, ...)&quot;</p> <h3>splot</h3>
<p>Generate 3D plots. Synonym for &quot;plot(trid =&gt; 1, ...)&quot;</p> <h3>lines</h3>
<p>Generates plots with lines, by default. Shorthand for &quot;plot(globalwith =&gt; 'lines', ...)&quot;</p> <h3>points</h3>
<p>Generates plots with points, by default. Shorthand for &quot;plot(globalwith =&gt; 'points', ...)&quot;</p> <h3>image</h3>
<p>Displays an image (either greyscale or RGB). Shorthand for &quot;plot(globalwith =&gt; 'image', ...)&quot;</p> <h3>imag</h3>
<p>Synonym for &quot;image&quot;, for people who grew up with PDL::Graphics::PGPLOT and can't remember the closing 'e'</p> <h3>fits</h3>
<p>Displays a FITS image. Synonym for &quot;plot(globalwith =&gt; 'fits', ...)&quot;.</p> <h3>multiplot_generate</h3>
<p>Called with the same arguments as &quot;multiplot&quot;, it returns the text that would be sent to Gnuplot. Added in 2.025.</p> <h3>multiplot</h3>
<pre> $a = (xvals(101)/100) * 6 * 3.14159/180;
 $b = sin($a);
 $w-&gt;multiplot(layout=&gt;[2,2,&quot;columnsfirst&quot;]);
 $w-&gt;plot({title=&gt;&quot;points&quot;},with=&gt;&quot;points&quot;,$a,$b);
 $w-&gt;plot({title=&gt;&quot;lines&quot;}, with=&gt;&quot;lines&quot;, $a,$b);
 $w-&gt;multiplot_next; # with Gnuplot 4.7+
 $w-&gt;plot({title=&gt;&quot;image&quot;}, with=&gt;&quot;image&quot;, $a-&gt;(*1) * $b );
 $w-&gt;end_multi();
</pre>
<p>Plot multiple plots into a single page of output.</p>
<p>The &quot;multiplot&quot; method enables multiplot mode in gnuplot, which permits multiple plots on a single pane. Plots can be lain out in a grid, or can be lain out freeform using the &quot;size&quot; and &quot;origin&quot; plot options for each of the individual plots.</p>
<p>It is not possible to change the terminal or output device when in multiplot mode; if you try to do that, by setting one of those plot options, PDL::Graphics::Gnuplot will throw an error.</p>
<p>The options hash will accept:</p>
<dl> 
<dt>layout - define a regular grid of plots to multiplot</dt> 
<dd>&quot;layout&quot; should be followed by an ARRAY ref that contains at least number of columns (&quot;NX&quot;) followed by number of rows (&quot;NY). After that, you may include any of the &quot;rowsfirst&quot;, &quot;columnsfirst&quot;, &quot;downwards&quot;, or &quot;upwards&quot; keywords to specify traversal order through the grid. Only the first letter is examined, so (e.g.) &quot;down&quot; or even &quot;dog&quot; works the same as &quot;downwards&quot;.</dd> 
<dt>title - define a title for the entire page</dt> 
<dd>&quot;title&quot; should be followed by a single scalar containing the title string.</dd> 
<dt>scale - make gridded plots larger or smaller than their allocated space</dt> 
<dd>&quot;scale&quot; takes either a scalar or an array ref containing one or two values. If only one value is supplied, it is a general scale factor of each plot in the grid. If two values are supplied, the first is an X stretch factor for each plot in the grid, and the second is a Y stretch factor for each plot in the grid.</dd> 
<dt>offset - offset each plot from its grid origin</dt> 
<dd>&quot;offset&quot; takes an array ref containing two values, that control placement of each plot within the grid.</dd>
</dl> <h3>multiplot_next_generate</h3>
<p>Called with the same arguments as &quot;multiplot_next&quot;, it returns the text that would be sent to Gnuplot. Exportable. Added in 2.025.</p> <h3>multiplot_next</h3>
<p>Skip one plot. Added in 2.025. Requires Gnuplot 4.7+.</p> <h3>end_multi_generate</h3>
<p>Called with the same arguments as &quot;end_multi&quot;, it returns the text that would be sent to Gnuplot. Exportable. Added in 2.025.</p> <h3>end_multi</h3>
<pre> $w=gpwin();
 $w-&gt;multiplot(layout=&gt;[2,1]);
 $w-&gt;plot({title=&gt;&quot;points&quot;},with=&gt;'points',$a,$b);
 $w-&gt;plot({title=&gt;&quot;lines&quot;},with=&gt;&quot;lines&quot;,$a,$b);
 $w-&gt;end_multi();
</pre>
<p>Ends a multiplot block (i.e. a block of plots that are meant to render to a single page).</p> <h3>read_mouse</h3>
<pre>  ($x,$y,$char,$modstring) = $w-&gt;read_mouse($message);
  $hash = $w-&gt;read_mouse($message);
</pre>
<p>Get a mouse click or keystroke from the active interactive plot window.</p>
<p>For interactive devices (e.g. x11, wxt, aqua), read_mouse lets you accept a keystroke or mouse button input from the gnuplot window. In list context, it returns four arguments containing the reported X, Y, keystroke character, and modifiers packed in a string. In scalar context, it returns a hash ref containing those things.</p>
<p>read_mouse blocks execution for input, but responds gracefully to interrupts.</p> <h3>read_polygon</h3>
<pre>  $points = $w-&gt;read_polygon(%opt)
</pre>
<p>Read in a polygon by accepting mouse clicks. The polygon is returned as a 2xN PDL of ($x,$y) values in scientific units. Acceptable options are:</p>
<dl> 
<dt>message - what to print before collecting points</dt> 
<dd>There are some printf-style escapes for the prompt: <p>* %c - expands to &quot;an open&quot; or &quot;a closed&quot;</p> <p>* %n - number of points currently in the polygon</p> <p>* %N - number of points expected for the polygon</p> <p>* %k - list of all keys accepted</p> <p>* &quot;%%&quot; - %</p> </dd> 
<dt>prompt - what to print to prompt the user for the next point</dt> 
<dd>&quot;prompt&quot; uses the same escapes as &quot;message&quot;.</dd> 
<dt>n_points - number of points to accept (or 0 for indefinite)</dt> 
<dd>With 0 value, points are accepted until the user presses 'q' or 'ESC' on the keyboard with focus on the graph. With other value, points are accepted until that happens *or* until the number of points is at least n_points.</dd> 
<dt>actions - hash of callback code refs indexed by character for action</dt> 
<dd>You can optionally call a callback routine when any particular character is pressed. The actions table is a hash ref whose keys are characters and whose values are either code refs (to be called on the associated keypress) or array refs containing a short description string followed by a code ref. Non-printable characters (e.g. ESC, BS, DEL) are accessed via a hash followed by a three digit decimal ASCII code -- e.g. &quot;#127&quot; for DEL. Button events are indexed with the strings &quot;BUTTON1&quot;, &quot;BUTTON2&quot;, and &quot;BUTTON3&quot;, and modifications must be entered as well for shift, control, and <p>The code ref receives the arguments ($obj, $c, $poly,$x,$y,$mods), where:</p> </dd>
</dl> <dl> 
<dt>$obj is the plot object</dt> 
 
<dt>$c is the character (or &quot;BUTTON&quot;n&quot;&quot; string),</dt> 
 
<dt>$poly is a scalar ref; $$poly is the current polygon before the action,</dt> 
 
<dt>$x and $y are the current scientific coordinates, and</dt> 
 
<dt>$mods is the modifier string.</dt> 
<dd>You can't override the 'q' or '#027' (ESC) callbacks. You *can* override the BUTTON1 and DEL callbacks, potentially preventing the user from entering points at all! You should do that with caution.</dd> 
<dt>closed - (default false): generate a closed polygon</dt> 
<dd>This works by duplicating the initial point at the end of the point list.</dd> 
<dt>markup - (default 'linespoints'): style to use to render the polygon on the fly</dt> 
<dd>If this is set to a true value, it should be a valid 'with' specifier (curve option). The routine will call markup after each click.</dd>
</dl>  <h3>pause_until_close</h3>
<pre>  $w-&gt;pause_until_close;
</pre>
<p>Wait until the active interactive plot window is closed (e.g., by clicking the close button, hitting the close key-binding which defaults to &quot;q&quot;).</p>
<p>&quot;pause_until_close&quot; blocks execution until the close event.</p> <h3>terminfo</h3>
<pre>    use PDL::Graphics::Gnuplot qw/terminfo/;
    terminfo();        # print info about all known terminals
    terminfo 'aqua';   # print info about the aqua terminal
    $w = gpwin();
    $w-&gt;terminfo();
</pre>
<p>Print out information about gnuplot terminals and their custom option syntax.</p>
<p>The &quot;terminfo&quot; routine is a reference tool to describe the Gnuplot terminal types and the options they accept. It's mainly useful in interactive sessions. It outputs information directly to the terminal.</p> <h2>COMPATIBILITY</h2>
<p>Everything should work on all platforms that support Gnuplot and Perl. Currently, MacOS, Fedora and Debian Linux, Cygwin, and Microsoft Windows (under both Active State Strawberry Perl) have been tested to work, although the interprocess control link is not as reliable under Microsoft Windows as under POSIX systems. Please report successes or failures on other platforms to the authors. A transcript of a failed run with {tee =&gt; 1} would be most helpful.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/drzowie/PDL-Graphics-Gnuplot&gt;</p> <h2>AUTHOR</h2>
<p>Craig DeForest, &quot;&lt;craig@deforest.org&gt;&quot; and Dima Kogan, &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>STILL TO DO</h2>
<dl> 
<dt>some plot and curve options need better parsing:</dt> 

</dl> <dl> 
<dt>- labels need attention (plot option labels)</dt> 
<dd>They need to be handled as hashes, not just as array refs. Also, they don't seem to be working with timestamps. Further, deeply nested options (e.g. &quot;at&quot; for labels) need attention.</dd>
</dl> 
<dl> 
<dt>- new plot styles</dt> 
<dd>The &quot;boxplot&quot; plot style (new to gnuplot 4.6?) requires a different using syntax and will require some hacking to support.</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2011-2013 Craig DeForest and Dima Kogan</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Perl Artistic License included with the Perl language.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>

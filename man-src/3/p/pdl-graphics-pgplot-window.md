---
title: "PDL::Graphics::PGPLOT::Window(3)"
name: "pdl-graphics-pgplot-window"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-pgplot-window/"
description: "PDL::Graphics::PGPLOT::Window – A OO interface to PGPLOT windows"
---

<p>PDL::Graphics::PGPLOT::Window – A OO interface to PGPLOT windows</p> <h2>SYNOPSIS</h2>
<pre><code> pdl&gt; use PDL::Graphics::PGPLOT::Window
 pdl&gt; $win = pgwin(Device =&gt; '/xs');
 pdl&gt; $x = pdl [1..100]
 pdl&gt; $y = sqrt($x)
 pdl&gt; $win-&gt;line($y)
 pdl&gt; $win-&gt;hold()
 pdl&gt; $c = sin($x/10)*2 + 4
 pdl&gt; $win-&gt;line($c)</code></pre><p>In the following documentation the commands are not shown in their OO versions. This is for historical reasons and should not cause too much trouble.</p><h2>DESCRIPTION</h2>
<p>This package offers a OO interface to the PGPLOT plotting package. This is intended to replace the traditional interface in PDL::Graphics::PGPLOT and contains interfaces to a large number of PGPLOT routines. Below the usage examples for each function tend to be given in the non-OO version for historical reasons. This will slowly be changed, but in the meantime refer to the section on OO-interface below to see how to convert the usage information below to OO usage (it is totally trivial).</p>
<p>PDL::Graphics::PGPLOT::Window is an interface to the PGPLOT graphical libraries. It currently supports PGPLOT-5.2 and PGPLOT-5.2-cd2. The -cd2 version includes RGB output and anti-aliasing.</p>
<p>High-level plotting commands:</p>

<pre> imag       -  Display an image (uses pgimag/pggray/pgrgbi as appropriate)
 fits_imag  -  Display a FITS image in scientific coordinates
 cont       -  Display image as contour map
 fits_cont  -  Display a FITS image in scientific coordinates as a contour map
 vect       -  Display 2 images as a vector field
 fits_vect  -  Display 2 FITS images in sci. coordinates as a vector field
 ctab       -  Load an image colour table
 ctab_info  -  Get information about currently loaded colour table
 line       -  Plot vector as connected points
 tline      -  Plot a collection of vectors as lines
 lines      -  Plot a polyline, multicolor vector [broadcastable]
 points     -  Plot vector as points
 tpoints    -  Plot a collection of vectors as points [broadcastable]
 errb       -  Plot error bars
 bin        -  Plot vector as histogram (e.g. bin(hist($data)) )
 hi2d       -  Plot image as 2d histogram (not very good IMHO...)
 tcircle    -  Plot vectors as circles [broadcastable]
 label_axes -  Print axis titles
 legend     -  Create a legend with different texts, linestyles etc.
</pre>
<p>Low-level plotting commands:</p>

<pre> arrow      -  Draw an arrow
 poly       -  Draw a polygon
 rectangle  -  Draw a rectangle
 text       -  Write text in the plot area
 cursor     -  Interactively read cursor positions.
 circle     -  Draw a circle
 ellipse    -  Draw an ellipse.
</pre>
<p>Device manipulation commands:</p>

<pre> new           -  Construct a new output device
 pgwin         -  Exported hook to new()
 close         -  Close a PGPLOT output device.
 hold          -  Hold current plot window range - allows overlays etc.
 release       -  Release back to freshly autoscaling for each command.
 held          -  Indicates whether the current window is held.
 focus         -  Set focus to the given device.
 erase         -  Erase the current window (or panel).
 options       -  Get the options set for the present output device.
 id            -  The ID for the device.
 device        -  The device type.
 name          -  The window name.
</pre>
<p>Notes: $transform for image/cont etc. is used in the same way as the TR() array in the underlying PGPLOT FORTRAN routine but is, fortunately, zero-offset. The <b>transform()</b> routine can be used to create this ndarray.</p>
<p>For completeness: The transformation array connect the pixel index to a world coordinate such that:</p>

<pre> X = tr[0] + tr[1]*i + tr[2]*j
 Y = tr[3] + tr[4]*i + tr[5]*j
</pre> <h3>Variable passing and extensions</h3>
<p>In general variables are passed to the pgplot routines by using &quot;get_dataref&quot; to get the reference to the values. Before passing to pgplot routines however, the data are checked to see if they are in accordance with the format (typically dimensionality) required by the PGPLOT routines. This is done using the routine &quot;checkarg&quot; (internal to PGPLOT). This routine checks the dimensionality of the input data. If there are superfluous dimensions of size 1 they will be trimmed away until the dimensionality is correct. Example:</p>
<p>Assume an ndarray with dimensions (1,100,1,1) is passed to &quot;line&quot;, which expects its inputs to be vectors. &quot;checkarg&quot; will then return an ndarray with dimensions (100). If instead the same ndarray was passed to &quot;imag&quot;, which requires 2D ndarrays as output, &quot;checkarg&quot; would return an ndarray with dimensionality (100, 1) (Dimensions are removed from the <i>start</i>)</p>
<p>Thus, if you want to provide support for another PGPLOT function, the structure currently look like this (there are plans to use the Options package to simplify the options parsing):</p>

<pre> # Extract the hash(es) on the commandline
 ($arg, $opt)=_extract_hash(@_);
 &lt;Check the number of input parameters&gt;
 &lt;deal with $arg&gt;
 checkarg($x, 3); # For a hypothetical 3D routine.
 catch_signals {
   ...
   pgcube($n, $x-&gt;get_dataref);
 };
 1;
</pre>
<p>(the catch_signals block prevents problems with the perl-PGPLOT interface if the user hits Ctrl-C during an operation).</p> <h3>Setting options</h3>
<p>All routines in this package take a hash with options as an optional input. This options hash can be used to set parameters for the subsequent plotting without going via the PGPLOT commands.</p>
<p>This is implemented such that the plotting settings (such as line width, line style etc.) are affected only for that plot, any global changes made, say, with pgslw() are preserved. Some modifications apply when using the OO interface, see below.</p> <h3>Alphabetical listing of standard options</h3>
<p>The following options are always parsed. Whether they have any importance depend on the routine invoked - e.g. line style is irrelevant for &quot;imag&quot;, or the &quot;justify&quot; option is irrelevant if the display is on 'hold'. This is indicated in the help text for the commands below.</p>
<p>The options are not case sensitive and will match for unique substrings, but this is not encouraged as obscure options might invalidate what you thought was a unique substring.</p>
<p>In the listing below examples are given of each option. The actual option can then be used in a plot command by specifying it as an argument to the function wanted (it can be placed anywhere in the command list).</p>
<p>E.g:</p>

<pre> $opt={COLOR=&gt;2};
 line $x, $y, $opt; # This will plot a line with red color
</pre>
<p>If you are plotting to a hardcopy device then a number of options use a different name:</p>

<pre>  HardLW   instead of LineWidth
  HardCH   instead of CharSize
  HardFont instead of Font
  HardAxisColour instead of AxisColour
  HardColour     instead of Colour
</pre>
<p>[although I'm not sure when HardColour is actually used]</p>
<dl> 
<dt>align</dt> 
<dd>If &quot;pix&quot; is set, then images and plots are not stretched to fill the plot area. the &quot;align&quot; string tells how to align them within the available area. 'L' and 'R' shove the plot against the left and right edges, respectively; 'B' and 'T' shove the plot against the bottom and top edges. The default is to center the image. e.g. 'BL' puts the image on the bottom left corner, while 'CT' centers the image horizontally while placing it at the top of the available plot area. This defaults to 'BT' for non-justified images, to 'CC' for justified images.</dd> 
<dt>arrow</dt> 
<dd>This options allows you to set the arrow shape, and optionally size for arrows for the vect routine. The arrow shape is specified as a hash with the key FS to set fill style, ANGLE to set the opening angle of the arrow head, VENT to set how much of the arrow head is cut out and SIZE to set the arrowsize. <p>The following</p>  <pre> $opt = {ARROW =&gt; {FS=&gt;1, ANGLE=&gt;60, VENT=&gt;0.3, SIZE=&gt;5}};
    </pre> <p>will make a broad arrow of five times the normal size.</p> <p>Alternatively the arrow can be specified as a set of numbers corresponding to an extension to the syntax for pgsah. The equivalent to the above is</p>  <pre> $opt = {ARROW =&gt; pdl([1, 60, 0.3, 5})};
    </pre> <p>For the latter the arguments must be in the given order, and if any are not given the default values of 1, 45, 0.3 and 1.0 respectively will be used.</p> </dd> 
<dt>arrowsize</dt> 
<dd>The arrowsize can be specified separately using this option to the options hash. It is useful if an arrowstyle has been set up and one wants to plot the same arrow with several sizes. Please note that it is <b>not</b> possible to set arrowsize and character size in the same call to a plotting function. This should not be a problem in most cases.  <pre> $opt = {ARROWSIZE =&gt; 2.5};
    </pre> </dd> 
<dt>axis</dt> 
<dd>Set the axis value (see &quot;env&quot;). If you pass in a scalar you set the axis for the whole plot. You can also pass in an array ref for finer control of the axes. <p>If you set the option to a scalar value, you get one of a few standard layouts. You can specify them by name or by number:</p>  <pre> EMPTY  (-2) draw no box, axes or labels
 BOX    (-1) draw box only
 NORMAL (0)  draw box and label it with coordinates
 AXES   (1)  same as NORMAL, but also draw (X=0,Y=0) axes
 GRID   (2)  same as AXES, but also draw grid lines
 LOGX   (10) draw box and label X-axis logarithmically
 LOGY   (20) draw box and label Y-axis logarithmically
 LOGXY  (30) draw box and label both axes logarithmically
    </pre> <p>When using logarithmic axes (&quot;LOGX&quot;, &quot;LOGY&quot; and &quot;LOGXY&quot;) you normally need to log the data yourself, e.g.</p>  <pre>  line $x-&gt;log10, $y, {axis=&gt;'LOGX'};
    </pre> <p>For your convenience you can put PDL::Graphics::PGPLOT into autolog mode. In this mode a call to &quot;line&quot; or &quot;points&quot; will log the data for you and you can pass in the unmodified data, e.g.</p>  <pre>  autolog(1); # enable automatic logarithm calculation
  line $x, $y, {axis=&gt;'LOGX'}; # automatically displays logged x data
    </pre> <p>You can use the function interface to enable autologging:</p>  <pre>  autolog(1);
    </pre> <p>or use it with a window reference (mode switching on a per window basis)</p>  <pre>  $win-&gt;autolog(1);
    </pre> <p>&quot;autolog&quot; without arguments returns the current autolog setting (0=off, 1=on).</p> <p>If you set the &quot;AXIS&quot; option to an array ref, then you can specify the box/axis options separately for the horizontal (ordinate; X coordinate; 0th element) and vertical (abscissa; Y coordinate; 1st element)) axes. Each element of the array ref should contain a PGPLOT format string. Presence or absence of specific characters flags particular options. For normal numeric labels, the options are:</p>  <pre>  A : draw axis for this dimension.
  B : draw bottom (X) or left (Y) edge of frame.
  C : draw top (X) or right (Y) edge of frame.
  G : draw Grid of vertical (X) or horizontal (Y) lines.
  I : Invert ticks: draw them outside the plot rather than inside.
  L : Label the axis Logarithmically.
  P : Extend (&quot;Project&quot;) major tick marks outside the box.
  M : Numeric labels go in the alternate place above (X) or to the
           right (Y) of the viewport.
  N : Numeric labels go in the usual location below (X) or to the
           left  (Y) of the viewport
  T : Draw major tick marks at the major coordinate interval.
  S : Draw minor tick marks (subticks).
  V : Orient numeric labels Vertically.  Only applicable to Y.
           (The default is to write them parallel to the axis.)
  1 : Force decimal labelling, instead of automatic choice
  2 : Force exponential labeling, instead of automatic.
    </pre> <p>If you don't specify any axis value at all, the default is ['BCNST','BCNST'] for plots and ['BCINST','BCINST'] for images. (These list ref elements are handed on directly to the low-level PGPLOT routines).</p> <p>In addition, you can specify that your axis labels should be printed as days, hours, minutes, and seconds (ideal for julian dates and delta-t, or for angular quantities). You do that by setting additional character flags on the affected axis:</p>  <pre>  X : Use HH MM SS.S time labeling rather than conventional numeric
      labels.  The ordinate is in secsonds. Hours roll over at 24.
  Y : Like 'X' but the hour field runs past 24 if necessary.
  Z : Like 'X' but with a days field too (only shown where nonzero).
  H : Label the numbers with superscript d, h, m, and s symbols.
  D : Label the numbers with superscript o, ', and '' symbols.
  F : Omit first (lowest/leftmost) label; useful for tight layouts.
  O : Omit leading zeroes in numbers under 10 (e.g. &quot; 3h 3m 1.2s&quot;
      rather than &quot;03h 03m 01.2s&quot;).
    </pre> <p>For example, to plot a numeric quantity versus Julian day of the year in a standard boxed plot with tick marks, you can use [&quot;BNCSTZHO&quot;,&quot;BCNST&quot;].</p> </dd> 
<dt>border</dt> 
<dd>Normally the limits are chosen so that the plot just fits; with this option you can increase (or decrease) the limits by either a relative (ie a fraction of the original axis width) or an absolute amount. Either specify a hash array, where the keys are &quot;TYPE&quot; (set to 'relative' or 'absolute') and &quot;VALUE&quot; (the amount to change the limits by), or set to 1, which is equivalent to  <pre> BORDER =&gt; { TYPE =&gt; 'rel', VALUE =&gt; 0.05 }
    </pre> </dd> 
<dt>charsize</dt> 
<dd>Set the character/symbol size as a multiple of the standard size.  <pre> $opt = {CHARSIZE =&gt; 1.5}
    </pre> <p>The HardCH option should be used if you are plotting to a hardcopy device.</p> </dd> 
<dt>colour (or color)</dt> 
<dd>Set the colour to be used for the subsequent plotting. This can be specified as a number, and the most used colours can also be specified with name, according to the following table (note that this only works for the default colour map):  <pre>  0 - WHITE    1 - BLACK     2 - RED      3 - GREEN    4 - BLUE
  5 - CYAN     6 - MAGENTA   7 - YELLOW   8 - ORANGE  14 - DARKGRAY
 16 - LIGHTGRAY
    </pre> <p>However there is a much more flexible mechanism to deal with colour. The colour can be set as a 3 or 4 element anonymous array (or ndarray) which gives the RGB colours. If the array has four elements the first element is taken to be the colour index to change. For normal work you might want to simply use a 3 element array with R, G and B values and let the package deal with the details. The R,G and B values go from 0 to 1.</p> <p>In addition the package will also try to interpret non-recognised colour names using the default X11 lookup table, normally using the &quot;rgb.txt&quot; that came with PGPLOT.</p> <p>For more details on the handling of colour it is best that the user consults the PGPLOT documentation. Further details on the handling of colour can be found in the documentation for the internal routine &quot;_set_colour&quot;.</p> <p>The HardColour option should be used if you are plotting to a hardcopy device [this may be untrue?].</p> </dd> 
<dt>diraxis</dt> 
<dd>This sets the direction of the axes of a plot or image, when you don't explicitly set them with the XRange and YRange options. It's particularly useful when you want (for example) to put long wavelengths (larger numbers) on the left hand side of your plot, or when you want to plot an image in (RA,dec) coordinates. <p>You can use either a scalar or a two-element perl array. If you set it to 0 (the default) then PDL will guess which direction you want to go. If you set it to a positive number, the axis will always increase to the right. If you set it to a negative number, the axis will always increase to the left.</p> <p>For example, [0,0] is the default, which is usually right. [1,1] tells PGPLOT to always increase the axis values up and to the right. For a plot of intensity (y-axis) versus wavelength (x-axis) you could say [-1,1].</p> <p>This option is really only useful if you want to allow autoranging but need to set the direction that the axis goes. If you use the ranging options (&quot;XRange&quot; and &quot;YRange&quot;), you can change the direction by changing the order of the maximum and minimum values. That direction will override &quot;DirAxis&quot;.</p> </dd> 
<dt>filltype</dt> 
<dd>Set the fill type to be used by &quot;poly&quot;, &quot;circle&quot;, &quot;ellipse&quot;, and &quot;rectangle&quot; The fill can either be specified using numbers or name, according to the following table, where the recognised name is shown in capitals - it is case-insensitive, but the whole name must be specified.  <pre> 1 - SOLID
 2 - OUTLINE
 3 - HATCHED
 4 - CROSS_HATCHED
 $opt = {FILLTYPE =&gt; 'SOLID'};
    </pre> <p>(see below for an example of hatched fill)</p> </dd> 
<dt>font</dt> 
<dd>Set the character font. This can either be specified as a number following the PGPLOT numbering or name as follows (name in capitals):  <pre> 1 - NORMAL
 2 - ROMAN
 3 - ITALIC
 4 - SCRIPT
    </pre> <p>(Note that in a string, the font can be changed using the escape sequences &quot;\fn&quot;, &quot;\fr&quot;, &quot;\fi&quot; and &quot;\fs&quot; respectively)</p>  <pre> $opt = {FONT =&gt; 'ROMAN'};
    </pre> <p>gives the same result as</p>  <pre> $opt = {FONT =&gt; 2};
    </pre> <p>The HardFont option should be used if you are plotting to a hardcopy device.</p> </dd> 
<dt>hatching</dt> 
<dd>Set the hatching to be used if either fillstyle 3 or 4 is selected (see above) The specification is similar to the one for specifying arrows. The arguments for the hatching is either given using a hash with the key ANGLE to set the angle that the hatch lines will make with the horizontal, SEPARATION to set the spacing of the hatch lines in units of 1% of &quot;min(height, width)&quot; of the view surface, and PHASE to set the offset the hatching. Alternatively this can be specified as a 1x3 ndarray &quot;$hatch=pdl[$angle, $sep, $phase]&quot;.  <pre> $opt = {FILLTYPE =&gt; 'HATCHED',
         HATCHING =&gt; {ANGLE=&gt;30, SEPARATION=&gt;4}};
    </pre> <p>Can also be specified as</p>  <pre> $opt = {FILL=&gt; 'HATCHED', HATCH =&gt; pdl [30,4,0.0]};
    </pre> <p>For another example of hatching, see &quot;poly&quot;.</p> </dd> 
<dt>justify</dt> 
<dd>If &quot;justify&quot; is set true, then the plot axes are shrunk to fit the plot or image and it specifies the aspect ratio of pixel coordinates in the plot or image. Setting justify=&gt;1 will produce a correct-aspect-ratio, shrink-wrapped image or plot; setting justify=&gt;0.5 will do the same thing but with a short and fat plot. The difference between &quot;justify&quot; and &quot;pix&quot; is that &quot;pix&quot; does not affect the shape of the axes themselves.</dd> 
<dt>linestyle</dt> 
<dd>Set the line style. This can either be specified as a number following the PGPLOT numbering:  <pre> 1 - SOLID line
 2 - DASHED
 3 - DOT-DASH-dot-dash
 4 - DOTTED
 5 - DASH-DOT-DOT-dot
    </pre> <p>or using name (as given in capitals above). Thus the following two specifications both specify the line to be dotted:</p>  <pre> $opt = {LINESTYLE =&gt; 4};
 $varopt = {LINESTYLE =&gt; 'DOTTED'};
    </pre> <p>The names are not case sensitive, but the full name is required.</p> </dd> 
<dt>linewidth</dt> 
<dd>Set the line width. It is specified as a integer multiple of 0.13 mm.  <pre> $opt = {LINEWIDTH =&gt; 10}; # A rather fat line
    </pre> <p>The HardLW option should be used if you are plotting to a hardcopy device.</p> </dd> 
<dt>pitch</dt> 
<dd>Sets the number of data pixels per inch on the output device. You can set the &quot;unit&quot; (see below) to change this to any other PGPLOT unit (millimeters, pixels, etc.). Pitch is device independent, so an image should appear exactly the same size (e.g. &quot;Pitch=&gt;100&quot; is 100 dpi) regardless of output device.</dd> 
<dt>pix</dt> 
<dd>Sets the pixel aspect ratio height/width. The height is adjusted to the correct ratio, while maintaining any otherwise-set pitch or scale in the horizontal direction. Larger numbers yield tall, skinny pixels; smaller numbers yield short, fat pixels.</dd> 
<dt>scale</dt> 
<dd>Sets the number of output display pixels per data pixel. You can set the &quot;unit&quot; (see below) to change this to number of PGPLOT units (inches, millimeters, etc.) per data pixel. &quot;scale&quot; is deprecated, as it is not device-independent; but it does come in handy for quick work on digital displays, where aliasing might otherwise interfere with image interpretation. For example, &quot;scale=&gt;1&quot; displays images at their native resolution.</dd> 
<dt>Panel</dt> 
<dd>It is possible to define multiple plot ``panels'' with in a single window (see the NXPanel and NYPanel options in the constructor). You can explicitly set in which panel most plotting commands occur, by passing either a scalar or an array ref into the &quot;Panel&quot; option. There is also a panel method, but its use is deprecated because of a wart with the PGPLOT interface.</dd> 
<dt>plotting &amp; imaging range</dt> 
<dd>Explicitly set the plot range in x and y. X-range and Y-range are set separately via the aptly named options &quot;XRange&quot; and &quot;YRange&quot;. If omitted PGPLOT selects appropriate defaults (minimum and maximum of the data range in general). These options are ignored if the window is on hold.  <pre>  line $x, $y, {xr =&gt; [0,5]}; # y-range uses default
  line $x, $y, {XRange =&gt; [0,5], YRange =&gt; [-1,3]}; # fully specified range
  imag $im, {XRange =&gt; [30,50], YRange=&gt;[-10,30]};
  fits_imag $im, {XRange=&gt;[-2,2], YRange=&gt;[0,1]};
    </pre> <p>Imaging requires some thought if you don't want to lose a pixel off the edge of the image. Pixels are value-centered (they are centered on the coordinate whose value they represent), so the appropriate range to plot the entirety of a 100x100 pixel image is &quot;[-0.5,99.5]&quot; on each axis.</p> </dd>
</dl> <h2>OBJECT-ORIENTED INTERFACE</h2>
<p>This section will briefly describe how the PDL::Graphics::PGPLOT::Window package can be used in an object-oriented (OO) approach and what the advantages of this would be. We will start with the latter</p>
<dl> 
<dt>Multiple windows.</dt> 
<dd>For the common user it is probably most interesting to use the OO interface when handling several open devices at the same time. If you have one variable for each plot device it is easier to distribute commands to the right device at the right time. This is the angle we will take in the rest of this description.</dd> 
<dt>Coding and abstraction</dt> 
<dd>At a more fundamental level it is desirable to approach a situation where it is possible to have a generic plotting interface which gives access to several plotting libraries, much as PGPLOT gives access to different output devices. Thus in such a hypothetical package one would say:  <pre>  my $win1 = Graphics::new('PGPLOT', {Device =&gt; '/xs'});
  my $win2 = Graphics::new('gnuplot', {Background =&gt; 'Gray'};
    </pre> <p>From a more practical point of view such abstraction also comes in handy when you write a large program package and you do not want to import routines nilly-willy in which case an OO approach with method calls is a lot cleaner.</p> <p>The pgwin exported constructor, arguably, breaks this philosophy; hopefully it will ``wither away'' when other compatible modules are available.</p> </dd>
</dl>
<p>Anyway, enough philosophizing, let us get down to Earth and give some examples of the use of OO PGPLOT. As an example we will take Odd (which happens to be a common Norwegian name) who is monitoring the birth of rabbits in O'Fib-o-nachy's farm (alternatively they can of course be monitoring processes or do something entirely different). Odd wants the user to be able to monitor both the birth rates and accumulated number of rabbits and the spatial distribution of the births. Since these are logically different they choose to have two windows open:</p>

<pre>  $rate_win = PDL::Graphics::PGPLOT::Window-&gt;new(Device =&gt; '/xw',
              Aspect =&gt; 1, WindowWidth =&gt; 5, NXPanel =&gt; 2);
  $area_win = PDL::Graphics::PGPLOT::Window-&gt;new(Device =&gt; '/xw',
              Aspect =&gt; 1, WindowWidth =&gt; 5);
</pre>
<p>See the documentation for &quot;new&quot; below for a full overview of the options you can pass to the constructor.</p>
<p>Next, Odd wants to create plotting areas for subsequent plots and maybe show the expected theoretical trends</p>

<pre>  $rate_win-&gt;env(0, 10, 0, 1000, {XTitle =&gt; 'Days', YTitle =&gt; '#Rabbits'});
  $rate_win-&gt;env(0, 10, 0, 100, {Xtitle=&gt;'Days', Ytitle =&gt; 'Rabbits/day'});
  $area_win-&gt;env(0, 1, 0, 1, {XTitle =&gt; 'Km', Ytitle =&gt; 'Km'});
  # And theoretical prediction.
  $rate_win-&gt;line(sequence(10), fibonacci(10), {Panel =&gt; [1, 1]});
</pre>
<p>That is basically it. The commands should automatically focus the relevant window. Due to the limitations of PGPLOT this might however lead you to plot in the wrong panel... The package tries to be smart and do this correctly, but might get it wrong at times.</p> <h2>STATE and RECORDING</h2>
<p>A new addition to the graphics interface is the ability to record plot commands. This can be useful when you create a nice-looking plot on the screen that you want to re-create on paper for instance. Or if you want to redo it with slightly changed variables for instance. This is still under development and views on the interface are welcome.</p>
<p>The functionality is somewhat detached from the plotting functions described below so I will discuss them and their use here.</p>
<p>Recording is off by default. To turn it on when you create a new device you can set the &quot;Recording&quot; option to true, or you can set the $PDL::Graphics::PGPLOT::RECORDING variable to 1. I recommend doing the latter in your &quot;.perldlrc&quot; file at least since you will often have use for recording in the perldl or pdl2 script.</p> <h3>Use of recording</h3>
<p>The recording is meant to help you recreate a plot with new data or to a different device. The most typical situation is that you have created a beautiful plot on screen and want to have a Postscript file with it. In the dreary old world you needed to go back and execute all commands manually, but with this wonderful new contraption, the recorder, you can just replay your commands:</p>

<pre>  dev '/xs', {Recording =&gt; 1}
  $x = sequence(10)
  line $x, $x**2, {Linestyle =&gt; 'Dashed'}
  $s = retrieve_state() # Get the current tape out of the recorder.
  dev '/cps'
  replay $s
</pre>
<p>This should result in a &quot;pgplot.ps&quot; file with a parabola drawn with a dashed line. Note the command &quot;retrieve_state&quot; which retrieves the current state of the recorder and return an object (of type PDL::Graphics::State) that is used to replay commands later.</p> <h3>Controlling the recording</h3>
<p>Like any self-respecting recorder you can turn the recorder on and off using the &quot;turn_on_recording&quot; and &quot;turn_off_recording&quot; respectively. Likewise you can clear the state using the &quot;clear_state&quot; command.</p>

<pre>  $w=PDL::Graphics::PGPLOT::Window-&gt;new(Device =&gt; '/xs');
  $w-&gt;turn_on_recording;
  $x=sequence(10); $y=$x*$x;
  $w-&gt;line($x, $y);
  $w-&gt;turn_off_recording;
  $w-&gt;line($y, $x);
  $w-&gt;turn_on_recording;
  $w-&gt;line($x, $y*$x);
  $state = $w-&gt;retrieve_state();
</pre>
<p>We can then replay $state and get a parabola and a cubic plot.</p>

<pre>  $w-&gt;replay($state);
</pre> <h3>Tips and Gotchas!</h3>
<p>The data are stored in the state object as references to the real data. This leads to one good and one potentially bad consequence:</p>
<dl> 
<dt>The good is that you can create the plot and then subsequently redo the same plot using a different set of data. This is best explained by an example. Let us first create a simple gradient image and get a copy of the recording:</dt> 
<dd> <pre>  $im = sequence(10,10)
  imag $im
  $s=retrieve_state
    </pre> <p>Now this was a rather dull plot, and in reality we wanted to show an image using &quot;rvals&quot;. Instead of re-creating the plot (which of course here would be the simplest option) we just change $im:</p>  <pre>  $im -= sequence(10,10)
  $im += rvals(10,10)
    </pre> <p>Now replay the commands</p>  <pre>  replay $s
    </pre> <p>And hey presto! A totally different plot. Note however the trickery required to avoid losing reference to $im</p> </dd> 
<dt>This takes us immediately to the major problem with the recording though. Memory leakage! Since the recording keeps references to the data it can keep data from being freed (zero reference count) when you expect it to be. For instance, in this example, we lose totally track of the original $im variable, but since there is a reference to it in the state it will not be freed</dt> 
<dd> <pre>  $im = sequence(1000,1000)
  imag $im
  $s = retrieve_state
  $im = rvals(10,10)
    </pre> <p>Thus after the execution of these commands we still have a reference to a 1000x1000 array which takes up a lot of memory...</p> <p>The solution is to call &quot;clear&quot; on the state variable:</p>  <pre>  $s-&gt;clear()
    </pre> <p>(This is done automatically if the variable goes out of scope). I forsee this problem to most acute when working on the &quot;perldl&quot; or &quot;pdl2&quot; command line, but since this is exactly where the recording is most useful the best advice is just to be careful and call clear on state variables.</p> <p>If you are working with scripts and use large images for instance I would instead recommend that you do not turn on recording unless you need it.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>A more detailed listing of the functions and their usage follows. For all functions we specify which options take effect and what other options exist for the given function. The function descriptions below are all given for the non-OO usage for historical reasons, but since the conversion to an OO method is trivial there is no major need for concern. Whenever you see a function example of the form</p>

<pre>  Usage: a_simple_function($x, $y, $z [, $opt]);
</pre>
<p>and you wish to use the OO version, just let your mind read the above line as:</p>

<pre>  Usage: $win-&gt;a_simple_function($x, $y, $z [, $opt]);
</pre>
<p>where $win is a PDL::Graphics::PGPLOT::Window object. That is all.</p> <h3>Window control functions.</h3> <h3>pgwin</h3>
<p>Exported constructor for PGPLOT object/device/plot window.</p>

<pre> Usage: pgwin($opt);
 Usage: pgwin($option=&gt;$value,...);
 Usage: pgwin($device);
</pre>
<p>Parameters are passed on to <b>new()</b> and can either be specified by hash reference or as a list.</p>
<p>See the documentation fo PDL::Graphics::PGPLOT::Window::new for details.</p>
<p>Because pgwin is a convenience function, you can specify the device by passing in a single non-ref parameter. For even further convenience, you can even omit the '/' in the device specifier, so these two lines deliver the same result:</p>

<pre>    $win = pgwin(gif);
    $win = PDL::Graphics::PGPLOT::Window-&gt;new({Dev=&gt;'/gif'});
</pre> <h3>new</h3>
<p>Constructor for PGPLOT object/device/plot window.</p>

<pre>  Usage: PDL::Graphics::PGPLOT::Window-&gt;new($opt);
  Usage: PDL::Graphics::PGPLOT::Window-&gt;new($option=&gt;$value,...);
</pre>
<p>Options to <b>new()</b> can either be specified via a reference to a hash</p>

<pre>  $win = PDL::Graphics::PGPLOT::Window-&gt;new({Dev=&gt;'/xserve',ny=&gt;2});
</pre>
<p>or directly, as an array</p>

<pre>  # NOTE: no more {} !
  $win = PDL::Graphics::PGPLOT::Window-&gt;new(Dev=&gt;'/xserve',ny=&gt;2);
</pre>
<p>The following lists the recognised options:</p>
<dl> 
<dt>AspectRatio</dt> 
<dd>The aspect ratio of the image, in the sense vertical/horizontal. See the discussion on size setting.</dd> 
<dt>Device</dt> 
<dd>The type of device to use. The syntax of this is the one used by PGPLOT.</dd> 
<dt>Hold</dt> 
<dd>Hold the plot window so that subsequent plots can plot over existing plots. This can be adjusted with the hold() and release() methods.</dd> 
<dt>NXPanel</dt> 
<dd>The number of panels in the X-direction</dd> 
<dt>NYPanel</dt> 
<dd>The number of panels in the Y-direction</dd> 
<dt>Size</dt> 
<dd>Yet another way to identify the plot window size -- this takes a scalar or an array ref containing one, two, or three numbers. One number gives you a square window. Two gives you a rectangular window &quot;(X,Y)&quot;. Three lets you specify the unit compactly (e.g. &quot;[&lt;X&gt;,&lt;Y&gt;,1]&quot; for inches, &quot;[&lt;X&gt;,&lt;Y&gt;,2]&quot; for mm) but is deprecated in favor of using the &quot;Unit&quot; option. See the discussion on size setting.</dd> 
<dt>Unit</dt> 
<dd>The unit to use for size setting. PGPLOT accepts inch, mm, or pixel. The default unit is inches for historical reasons, but you can choose millimeters or (God forbid) pixels as well. String or numeric specifications are OK (0=normalized, 1=inches, 2=mm, 3=pixels). Normalized units make no sense here and are not accepted. Ideally someone will one day hook this into the CPAN units parser so you can specify window size in rods or attoparsecs.</dd> 
<dt>WindowName</dt> 
<dd>The name to give to the window. No particular use is made of this at present. It would be great if it was possible to change the title of the window frame.</dd> 
<dt>WindowWidth</dt> 
<dd>The width of the window in inches (or the specified Unit). See the discussion on size setting.</dd> 
<dt>WindowXSize and WindowYSize</dt> 
<dd>The width and height of the window in inches (or the specified Unit). See the discussion on size setting.</dd>
</dl>
<p>An important point to note is that the default values of most options can be specified by passing these to the constructor. All general options (common to several functions) can be adjusted in such a way, but function specific options can not be set in this way (this is a design limitation which is unlikely to be changed).</p>
<p>Thus the following call will set up a window where the default axis colour will be yellow and where plot lines normally have red colour and dashed linestyle.</p>

<pre>  $win = PDL::Graphics::PGPLOT::Window-&gt;new(Device =&gt; '/xs',
          AxisColour =&gt; 'Yellow', Colour =&gt; 'Red', LineStyle =&gt; 'Dashed');
</pre>
<p>Size setting: There are a gazillion ways to set window size, in keeping with TIMTOWTDI. In general you can get away with passing any unique combination of an &quot;&lt;X&gt;&quot; size, a &quot;&lt;Y&gt;&quot;size, and/or an aspect ratio. In increasing order of precedence, the options are: (&quot;Units&quot;, &quot;AspectRatio&quot;, &quot;WindowWidth&quot;, &quot;Window&lt;X,Y&gt;Size&quot;, &quot;Size&quot;).</p>
<p>So if you specify an AspectRatio *and* an X and a Y coordinate, the AspectRatio is ignored. Likewise, if you specify Units and a three-component Size, the Units option is ignored in favor of the numeric unit in the Size.</p>
<p>If you don't specify enough information to set the size of the window, you get the default pane size and shape for that device.</p> <h3>close</h3>
<p>Close a plot window</p>

<pre>  Usage: $win-&gt;close()
</pre>
<p>Close the current window. This does not necessarily mean that the window is removed from your screen, but it does ensure that the device is closed. E.g., on X Windows with &quot;/XSERVE&quot;, the window won't get closed, but it will with &quot;/XWINDOW&quot;.</p>
<p>A message will be printed to STDOUT giving the name of the file created if the plot was made to a hardcopy device and $PDL::verbose is true.</p> <h3>held</h3>
<p>Check if a window is on hold</p>

<pre>  $is_held = $win-&gt;held();
</pre>
<p>Function to check whether the window is held or not.</p> <h3>hold</h3>
<p>Hold the present window.</p>

<pre> Usage: $win-&gt;hold()
</pre>
<p>Holds the present window so that subsequent plot commands overplots.</p> <h3>panel</h3>
<p>Switch to a different panel</p>

<pre>  $win-&gt;panel(&lt;num&gt;);
</pre>
<p>Move to a different panel on the plotting surface. Note that you will need to erase it manually if that is what you require.</p>
<p>This routine currently does something you probably don't want, and hence is deprecated for most use: if you say</p>

<pre>  $win-&gt;panel(1);
  $win-&gt;imag($image);
</pre>
<p>then $image will actually be displayed in panel <b>2</b>. That's because the main plotting routines such as line and imag all advance the panel when necessary. Instead, it's better to use the Panel option within plotting commands, if you want to set the panel explicitly.</p> <h3>release</h3>
<p>Release a plot window.</p>

<pre>   $win-&gt;release()
</pre>
<p>Release a plot window so that subsequent plot commands move to the next panel or erase the plot and create a new plot.</p> <h3>erase</h3>
<p>Erase plot</p>

<pre>  $win-&gt;erase($opt);
</pre>
<p>Erase a plot area. This accepts the option &quot;Panel&quot; or alternatively a number or array reference which makes it possible to specify the panel to erase when working with several panels.</p> <h3>Plotting functions</h3> <h3>env</h3>
<p>Define a plot window, and put graphics on 'hold'</p>

<pre> $win-&gt;env( $xmin, $xmax, $ymin, $ymax, [$justify, $axis] );
 $win-&gt;env( $xmin, $xmax, $ymin, $ymax, [$options] );
</pre>
<p>$xmin, $xmax, $ymin, $ymax are the plot boundaries. $justify is a boolean value (default is <b>0</b>); if true the axes scales will be the same (see &quot;justify&quot;). $axis describes how the axes should be drawn (see &quot;axis&quot;) and defaults to <b>0</b>.</p>
<p>If the second form is used, $justify and $axis can be set in the options hash, for example:</p>

<pre> $win-&gt;env( 0, 100, 0, 50, {JUSTIFY =&gt; 1, AXIS =&gt; 'GRID',
                            CHARSIZE =&gt; 0.7} );
</pre>
<p>In addition the following options can also be set for &quot;env&quot;:</p>
<dl> 
<dt>PlotPosition</dt> 
<dd>The position of the plot on the page relative to the view surface in normalised coordinates as an anonymous array. The array should contain the lower and upper X-limits and then the lower and upper Y-limits. To place two plots above each other with no space between them you could do  <pre>  $win-&gt;env(0, 1, 0, 1, {PlotPosition =&gt; [0.1, 0.5, 0.1, 0.5]});
  $win-&gt;env(5, 9, 0, 8, {PlotPosition =&gt; [0.1, 0.5, 0.5, 0.9]});
    </pre> </dd> 
<dt>Axis, Justify, Border</dt> 
<dd>See the description of general options for these options.</dd> 
<dt>AxisColour</dt> 
<dd>Set the colour of the coordinate axes.</dd> 
<dt>XTitle, YTitle, Title, Font, CharSize</dt> 
<dd>Axes titles and the font and size to print them.</dd>
</dl> <h3>label_axes</h3>
<p>Label plot axes</p>

<pre>  $win-&gt;label_axes(&lt;xtitle&gt;, &lt;ytitle&gt;, &lt;plot title&gt;, $options);
</pre>
<p>Draw labels for each axis on a plot.</p> <h3>imag</h3>
<p>Display an image (uses pgimag()/pggray() as appropriate)</p>

<pre> $win-&gt;imag ( $image,  [$min, $max, $transform], [$opt] )
</pre>
<p>NOTES</p>
<p>$transform for image/cont etc. is used in the same way as the TR() array in the underlying PGPLOT FORTRAN routine but is, fortunately, zero-offset. The <b>transform()</b> routine can be used to create this ndarray.</p>
<p>If $image is two-dimensional, you get a grey or pseudocolor image using the scalar values at each X,Y point. If $image is three-dimensional and the third dimension has order 3, then it is treated as an RGB true-color image via &quot;rgbi&quot;.</p>
<p>There are several options related to scaling. By default, the image is scaled to fit the PGPLOT default viewport on the screen. Scaling, aspect ratio preservation, and 1:1 pixel mapping are available. (1:1 pixel mapping is useful for avoiding display artifacts, but it's not recommended for final output as it's not device-independent.)</p>
<p>Here's an additional complication: the &quot;pixel&quot; stuff refers not (necessarily) to normal image pixels, but rather to <i>transformed</i> image pixels. That is to say, if you feed in a transform matrix via the &quot;TRANSFORM&quot; option, the &quot;PIX&quot;, &quot;SCALE&quot;, etc. options all refer to the transformed coordinates and not physical image pixels. That is a Good Thing because it, e.g., lets you specify plate scales of your output plots directly! See fits_imag for an example application. If you do not feed in a transform matrix, then the identity matrix is applied so that the scaling options refer to original data pixels.</p>
<p>To draw a colour bar (or wedge), either use the &quot;DrawWedge&quot; option, or the draw_wedge() routine (once the image has been drawn).</p>
<p>Options recognised:</p>
<dl> 
<dt>ITF</dt> 
<dd>the image transfer function applied to the pixel values. It may be one of 'LINEAR', 'LOG', 'SQRT' (lower case is acceptable). It defaults to 'LINEAR'.</dd> 
<dt>MIN</dt> 
<dd>Sets the minimum value to be used for calculation of the color-table stretch.</dd> 
<dt>MAX</dt> 
<dd>Sets the maximum value for the same.</dd> 
<dt>RANGE</dt> 
<dd>A more compact way to specify MIN and MAX, as a list: you can say &quot;Range=&gt;[0,10]&quot; to scale the color table for brightness values between 0 and 10 in the image data.</dd> 
<dt>CRANGE</dt> 
<dd>Image values between MIN and MAX are scaled to an interval in normalized color domain space, on the interval [0,1], before lookup in the window's color table. CRANGE lets you use only a part of the color table by specifying your own range -- e.g. if you say &quot;CRange=&gt;[0.25,0.75]&quot; then only the middle half of the pseudocolor space will be used. (See the writeup on <b>ctab()</b>.)</dd> 
<dt>TRANSFORM</dt> 
<dd>The PGPLOT transform 'matrix' as a 6x1 vector for display</dd> 
<dt>DrawWedge</dt> 
<dd>set to 1 to draw a colour bar (default is 0)</dd> 
<dt>Wedge</dt> 
<dd>see the <b>draw_wedge()</b> routine</dd>
</dl>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, JUSTIFY, SCALE, PIX, PITCH, ALIGN, XRANGE, YRANGE
</pre>

<pre>   To see an image with maximum size in the current window, but square
   pixels, say:
         $win-&gt;imag( $x, { PIX=&gt;1 } );
   An alternative approach is to try:
         $win-&gt;imag( $x, { JUSTIFY=&gt;1 } );
   To see the same image, scaled 1:1 with device pixels, say:
         $win-&gt;imag( $x, { SCALE=&gt;1 } );
   To see an image made on a device with 1:2 pixel aspect ratio, with
   X pixels the same as original image pixels, say
         $win-&gt;imag( $x, { PIX=&gt;0.5, SCALE=&gt;2 } );
   To display an image at 100 dpi on any device, say:
         $win-&gt;imag( $x, { PITCH=&gt;100 } );
   To display an image with 100 micron pixels, say:
         $win-&gt;imag( $x, { PITCH=&gt;10, UNIT=&gt;'mm' } );
</pre> <h3>imag1</h3>
<p>Display an image with correct aspect ratio</p>

<pre> $win-&gt;imag1 ( $image, [$min, $max, $transform], [$opt] )
</pre>
<p>This is syntactic sugar for</p>

<pre>  $win-&gt;imag( { PIX=&gt;1, ALIGN=&gt;'CC' } );
</pre> <h3>rgbi</h3>
<p>Display an RGB color image</p>
<p>The calling sequence is exactly like &quot;imag&quot;, except that the input image must have three dimensions: &quot;N x M x 3&quot;. The last dimension is the (R,G,B) color value. This routine requires <b>pgplot 5.3devel</b> or later. Calling rgbi explicitly is not necessary, as calling image with an appropriately dimensioned RGB triplet makes it fall through to rgbi.</p> <h3>fits_imag</h3>
<p>Display a FITS image with correct axes</p>

<pre>  $win-&gt;fits_imag( image,  [$min, $max], [$opt] );
</pre>
<p>NOTES</p>
<dl> 
<dt>Titles:</dt> 
<dd>Currently fits_imag also generates titles for you by default and appends the FITS header scientific units if they're present. So if you say  <pre>  $pdl-&gt;hdr-&gt;{CTYPE1} = &quot;Flamziness&quot;;
  $pdl-&gt;hdr-&gt;{CUNIT1} = &quot;milliBleems&quot;;
  $win-&gt;fits_imag($pdl);
    </pre> <p>then you get an X title of &quot;Flamziness (milliBleems)&quot;. But you can (of course) override that by specifying the XTitle and YTitle switches:</p>  <pre>  $win-&gt;fits_imag($pdl,{Xtitle=&gt;&quot;Arbitrary&quot;});
    </pre> <p>will give you &quot;Arbitrary&quot; as an X axis title, regardless of what's in the header.</p> </dd> 
<dt>Scaling and aspect ratio:</dt> 
<dd>If CUNIT1 and CUNIT2 (or, if they're missing, CTYPE1 and CTYPE2) agree, then the default pixel aspect ratio is 1 (in scientific units, NOT in original pixels). If they don't agree (as for a spectrum) then the default pixel aspect ratio is adjusted automatically to match the plot viewport and other options you've specified. <p>You can override the image scaling using the SCALE, PIX, or PITCH options just as with the <b>imag()</b> method -- but those parameters refer to the scientific coordinate system rather than to the pixel coordinate system (e.g. &quot;PITCH=&gt;100&quot; means &quot;100 scientific units per inch&quot;, and &quot;SCALE=&gt;1&quot; means &quot;1 scientific unit per device pixel&quot;). See the <b>imag()</b> writeup for more info on these options.</p> <p>The default value of the &quot;ALIGN&quot; option is 'CC' -- centering the image both vertically and horizontally.</p> </dd> 
<dt>Axis direction:</dt> 
<dd>By default, fits_imag tries to guess which direction your axes are meant to go (left-to-right or right-to-left) using the CDELT keywords: if &quot;CDELT&quot; is negative, then rather than reflecting the image fits_imag will plot the X axis so that the highest values are on the left. <p>This is the most convenient behavior for folks who use calibrated (RA,DEC) images, but it is technically incorrect. To force the direction, use the DirAxis option. Setting &quot;DirAxis=&gt;1&quot; (abbreviated &quot;di=&gt;1&quot;) will force the scientific axes to increase to the right, reversing the image as necessary.</p> </dd> 
<dt>Color wedge:</dt> 
<dd>By default fits_imag draws a color wedge on the right; you can explicitly set the &quot;DrawWedge&quot; option to 0 to avoid this. Use the &quot;WTitle&quot; option to set the wedge title.</dd> 
<dt>Alternate WCS coordinates:</dt> 
<dd>The default behaviour is to use the primary/default WCS information in the FITS header (i.e. the &quot;CRVAL1&quot;,&quot;CRPIX1&quot;,... keywords). The Greisen et al. standard (&lt;http://fits.cv.nrao.edu/documents/wcs/wcs.html&gt;) allows alternative/additional mappings to be included in a header; these are denoted by the letters &quot;A&quot; to &quot;Z&quot;. If you know that your image contains such a mapping then you can use the &quot;WCS&quot; option to select the appropriate letter. For example, if you had read in a Chandra image created by the CIAO software package then you can display the image in the &quot;physical&quot; coordinate system by saying:  <pre>  $win-&gt;fits_imag( $pdl, { wcs =&gt; 'p' } );
    </pre> <p>The identity transform is used if you select a mapping for which there is no information in the header. Please note that this support is <b>experimental</b> and is not guaranteed to work correctly; please see the documentation for the &quot;_FITS_tr&quot; routine for more information.</p> </dd>
</dl> <h3>fits_rgbi</h3>
<p>Display an RGB FITS image with correct axes</p>

<pre>  $win-&gt;fits_rgbi( image, [$min,$max], [$opt] );
</pre>
<p>Works exactly like &quot;fits_imag&quot;, but the image must be in (X,Y,RGB) form. Only the first two axes of the FITS header are examined.</p> <h3>fits_cont</h3>
<p>Draw contours of an image, labelling the axes using the WCS information in the FITS header of the image.</p>

<pre>  $win-&gt;fits_cont( image, [$contours, $transform, $misval], [$opt] )
</pre>
<p>Does the same thing for the &quot;cont&quot; routine that &quot;fits_imag&quot; does for the &quot;imag&quot; routines.</p> <h3>draw_wedge</h3>
<p>Add a wedge (colour bar) to an image.</p>

<pre> $win-&gt;draw_wedge( [$opt] )
</pre>
<p>Adds a wedge - shows the mapping between colour and value for a pixel - to the current image. This can also be achieved by setting &quot;DrawWedge&quot; to 1 when calling the &quot;imag&quot; routine.</p>
<p>The colour and font size are the same as used to draw the image axes (although this will probably fail if you did it yourself). To control the size and location of the wedge, use the &quot;Wedge&quot; option, giving it a hash reference containing any of the following:</p>
<dl> 
<dt>Side</dt> 
<dd>Which side of the image to draw the wedge: can be one of 'B', 'L', 'T', or 'R'. Default is <b>'R'</b>.</dd> 
<dt>Displacement</dt> 
<dd>How far from the edge of the image should the wedge be drawn, in units of character size. To draw within the image use a negative value. Default is <b>1.5</b>.</dd> 
<dt>Width</dt> 
<dd>How wide should the wedge be, in units of character size. Default is <b>2</b>.</dd> 
<dt>Label</dt> 
<dd>A text label to be added to the wedge. If set, it is probably worth increasing the &quot;Width&quot; value by about 1 to keep the text readable. Default is <b>''</b>. This is equivalent to the &quot;WTitle&quot; option to &quot;imag&quot;, &quot;fits_imag&quot;, and similar methods.</dd> 
<dt>ForeGround (synonym Fg)</dt> 
<dd>The pixel value corresponding to the &quot;maximum&quot; colour. If &quot;undef&quot;, uses the value used by &quot;imag&quot; (recommended choice). Default is &quot;undef&quot;.</dd> 
<dt>BackGround (synonym Bg)</dt> 
<dd>The pixel value corresponding to the &quot;minimum&quot; colour. If &quot;undef&quot;, uses the value used by &quot;imag&quot; (recommended choice). Default is &quot;undef&quot;.</dd>
</dl>

<pre> $x = rvals(50,50);
 $win = PDL::Graphics::PGPLOT::Window-&gt;new();
 $win-&gt;imag( $x, { Justify =&gt; 1, ITF =&gt; 'sqrt' } );
 $win-&gt;draw_wedge( { Wedge =&gt; { Width =&gt; 4, Label =&gt; 'foo' } } );
 # although the following might be more sensible
 $win-&gt;imag( $x, { Justify =&gt; 1, ITF =&gt; 'sqrt', DrawWedge =&gt; 1,
     Wedge =&gt; { Width =&gt; 4, Label =&gt; 'foo'} } );
</pre> <h3>ctab</h3>
<p>Load an image colour table.</p>

<pre> Usage:
</pre>

<pre>   ctab ( $name, [$contrast, $brightness] ) # Builtin col table
   ctab ( $ctab, [$contrast, $brightness] ) # $ctab is Nx4 array
   ctab ( $levels, $red, $green, $blue, [$contrast, $brightness] )
   ctab ( '', $contrast, $brightness ) # use last color table
</pre>
<p>Note: See PDL::Graphics::LUT for access to a large number of colour tables.</p>
<p>Notionally, all non-RGB images and vectors have their colors looked up in the window's color table. Colors in images and such are scaled to a normalized pseudocolor domain on the line segment [0,1]; the color table is a piecewise linear function that maps this one-dimensional scale to the three-dimensional normalized RGB color space [0,1]^3.</p>
<p>You can specify specific indexed colors by appropriate use of the (levels,red,green,blue) syntax -- but that is deprecated, since the actual available number of colors can change depending on the output device. (Someone needs to write a specific hardware-dependent lookup table interface).</p>
<p>See also &quot;imag&quot; for a description of how to use only part of the color table for a particular image.</p> <h3>ctab_info</h3>
<p>Return information about the currently loaded color table</p> <h3>autolog</h3>
<p>Turn on automatic logarithmic scaling in &quot;line&quot; and &quot;points&quot;</p>

<pre>  Usage:  autolog([0|1]);
</pre>
<p>Setting the argument to 1 turns on automatic log scaling and setting it to zero turns it off again. The function can be used in both the object oriented and standard interface. To learn more, see the documentation for the axis option.</p>

<pre>   my $win = PDL::Graphics::PGPLOT::Window-&gt;new(dev=&gt;'/xserve');
   my $x=sequence(10);
   my $y=$x*$x+1;
   $win-&gt;autolog(1);
   $win-&gt;line($x,$y, {Axis =&gt; 'LogY'});
</pre> <h3>line</h3>
<p>Plot vector as connected points</p>
<p>If the 'MISSING' option is specified, those points in the $y vector which are equal to the MISSING value are not plotted, but are skipped over. This allows one to quickly draw multiple lines with one call to &quot;line&quot;, for example to draw coastlines for maps.</p>

<pre> Usage: line ( [$x,] $y, [$opt] )
</pre>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, COLO(U)R, LINESTYLE, LINEWIDTH, MISSING,
 JUSTIFY, SCALE, PITCH, PIX, ALIGN
</pre>

<pre> $x = sequence(10)/10.;
 $y = sin($x)**2;
 # Draw a red dot-dashed line
 line $x, $y, {COLOR =&gt; 'RED', LINESTYLE=&gt;3};
</pre> <h3>lines</h3>
<p>Plot a list of vectors as discrete sets of connected points</p>
<p>This works much like &quot;line&quot;, but for discrete sets of connected points. There are two ways to break lines: you can pass in x/y coordinates just like in &quot;line&quot;, but with an additional &quot;pen&quot; ndarray that indicates whether the pen is up or down on the line segment following each point (so you set it to zero at the end of each line segment you want to draw); or you can pass in an array ref containing a list of single polylines to draw.</p>
<p>Happily, there's extra meaning packed into the &quot;pen&quot; ndarray: it multiplies the COLO(U)R that you set, so if you feed in boolean values you get what you expect -- but you can also feed in integer or floating-point values to get multicolored lines.</p>
<p>Furthermore, the sign bit of &quot;pen&quot; can be used to draw hairline segments: if &quot;pen&quot; is negative, then the segment is drawn as though it were positive but with LineWidth and HardLW set to 1 (the minimum).</p>
<p>Equally happily, even if you are using the array ref mechanism to break your polylines you can feed in an array ref of &quot;pen&quot; values to take advantage of the color functionality or further dice your polylines.</p>
<p>Note that, unlike &quot;line&quot;, &quot;lines&quot; has no no specify-$y-only calling path. That's because &quot;lines&quot; is intended more for line art than for plotting, so you always have to specify both $x and $y.</p>
<p>Infinite or bad values are ignored -- that is to say, if your vector contains a non-finite point, that point breaks the vector just as if you set pen=0 for both that point and the point before it.</p>

<pre> Usage: $w-&gt;lines( $x, $y, [$pen], [$opt] );
        $w-&gt;lines( $xy, [$pen], [$opt] );
        $w-&gt;lines( \@xvects, \@yvects, [\@pen], [$opt] );
        $w-&gt;lines( \@xyvects, [\@pen], [$opt] );
</pre>
<p>The following standard options influence this command: <br/> AXIS, BORDER, COLO(U)R, LINESTYLE, LINEWIDTH, MISSING, <br/> JUSTIFY, SCALE, PITCH, PIX, ALIGN</p>
<p>CAVEAT:</p>
<p>Setting &quot;pen&quot; elements to 0 prevents drawing altogether, so you can't use that to draw in the background color.</p> <h3>points</h3>
<p>Plot vector as points</p>

<pre> Usage: points ( [$x,] $y, [$symbol(s)], [$opt] )
</pre>
<p>Options recognised:</p>

<pre>   SYMBOL - Either an ndarray with the same dimensions as $x, containing
            the symbol associated to each point or a number specifying
            the symbol to use for every point, or a name specifying the
            symbol to use according to the following (recognised name in
             capital letters):
             0 - SQUARE   1 - DOT     2 - PLUS     3 - ASTERISK
             4 - CIRCLE   5 - CROSS   7 - TRIANGLE 8 - EARTH
             9 - SUN     11 - DIAMOND 12- STAR
 PLOTLINE - If this is &gt;0 a line will be drawn through the points.
</pre>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, CHARSIZE, COLOUR, LINESTYLE, LINEWIDTH,
 JUSTIFY, SCALE, PIX, PITCH, ALIGN
</pre>
<p>&quot;SymbolSize&quot; allows adjusting the symbol size, it defaults to CharSize.</p>
<p>The &quot;ColorValues&quot; option allows one to plot XYZ data with the Z axis mapped to a color value. For example:</p>

<pre> use PDL::Graphics::LUT;
 ctab(lut_data('idl5')); # set up color palette to 'idl5'
 points ($x, $y, {ColorValues =&gt; $z});
</pre>

<pre> $y = sequence(10)**2+random(10);
 # Plot blue stars with a solid line through:
 points $y, {PLOTLINE =&gt; 1, COLOUR =&gt; BLUE, symbol =&gt; STAR}; # case insensitive
</pre> <h3>errb</h3>
<p>Plot error bars (using pgerrb())</p>
<p>Usage:</p>

<pre> errb ( $y, $yerrors, [$opt] )
 errb ( $x, $y, $yerrors, [$opt] )
 errb ( $x, $y, $xerrors, $yerrors, [$opt] )
 errb ( $x, $y, $xloerr, $xhierr, $yloerr, $yhierr, [$opt])
</pre>
<p>Any of the error bar parameters may be &quot;undef&quot; to omit those error bars.</p>
<p>Options recognised:</p>

<pre>   TERM - Length of terminals in multiples of the default length
 SYMBOL - Plot the datapoints using the symbol value given, either
          as name or number - see documentation for 'points'
</pre>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, CHARSIZE, COLOUR, LINESTYLE, LINEWIDTH,
 JUSTIFY, SCALE, PIX, PITCH, ALIGN
</pre>

<pre> $y = sequence(10)**2+random(10);
 $sigma=0.5*sqrt($y);
 errb $y, $sigma, {COLOUR =&gt; RED, SYMBOL =&gt; 18};
 # plot X bars only
 errb( $x, $y, $xerrors, undef );
 # plot negative going bars only
 errb( $x, $y, $xloerr, undef, $yloerr, undef );
</pre> <h3>cont</h3>
<p>Display image as contour map</p>

<pre> Usage: cont ( $image,  [$contours, $transform, $misval], [$opt] )
</pre>
<p>Notes: $transform for image/cont etc. is used in the same way as the TR() array in the underlying PGPLOT FORTRAN routine but is, fortunately, zero-offset. The <b>transform()</b> routine can be used to create this ndarray.</p>
<p>Options recognised:</p>

<pre>    CONTOURS - A ndarray with the contour levels
      FOLLOW - Follow the contour lines around (uses pgcont rather than
               pgcons) If this is set &gt;0 the chosen linestyle will be
               ignored and solid line used for the positive contours
               and dashed line for the negative contours.
      LABELS - An array of strings with labels for each contour
 LABELCOLOUR - The colour of labels if different from the draw colour
               This will not interfere with the setting of draw colour
               using the colour keyword.
     MISSING - The value to ignore for contouring
   NCONTOURS - The number of contours wanted for automatical creation,
               overridden by CONTOURS
   TRANSFORM - The pixel-to-world coordinate transform vector
</pre>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, COLOUR, LINESTYLE, LINEWIDTH,
 JUSTIFY, SCALE, PIX, PITCH, ALIGN
</pre>

<pre> $x=sequence(10,10);
 $ncont = 4;
 $labels= ['COLD', 'COLDER', 'FREEZING', 'NORWAY']
 # This will give four blue contour lines labelled in red.
 cont $x, {NCONT =&gt; $ncont, LABELS =&gt; $labels, LABELCOLOR =&gt; RED,
           COLOR =&gt; BLUE}
</pre> <h3>bin</h3>
<p>Plot vector as histogram (e.g. &quot;bin(hist($data))&quot;)</p>

<pre> Usage: bin ( [$x,] $data )
</pre>
<p>Options recognised:</p>

<pre> CENTRE - (default=1) if true, the x values denote the centre of the
          bin otherwise they give the lower-edge (in x) of the bin
 CENTER - as CENTRE
</pre>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, COLOUR, JUSTIFY, LINESTYLE, LINEWIDTH
</pre> <h3>hi2d</h3>
<p>Plot image as 2d histogram (not very good IMHO...)</p>

<pre> Usage: hi2d ( $image, [$x, $ioff, $bias], [$opt] )
</pre>
<p>Options recognised:</p>

<pre> IOFFSET - The offset for each array slice. &gt;0 slants to the right
                                            &lt;0 to the left.
    BIAS - The bias to shift each array slice up by.
</pre>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, JUSTIFY, SCALE, PIX, PITCH, ALIGN
</pre>
<p>Note that meddling with the &quot;ioffset&quot; and &quot;bias&quot; often will require you to change the default plot range somewhat. It is also worth noting that if you have TriD working you will probably be better off using mesh3d or a similar command - see the PDL::Graphics::TriD module.</p>

<pre> $r=sequence(100)/50-1.0;
 $y=exp(-$r**2)*transpose(exp(-$r**2))
 hi2d $y, {IOFF =&gt; 1.5, BIAS =&gt; 0.07};
</pre> <h3>arrow</h3>
<p>Plot an arrow</p>

<pre> Usage: arrow($x1, $y1, $x2, $y2, [, $opt]);
</pre>
<p>Plot an arrow from &quot;$x1, $y1&quot; to &quot;$x2, $y2&quot;. The arrow shape can be set using the option &quot;Arrow&quot;. See the documentation for general options for details about this option (and the example below):</p>
<p>Example:</p>

<pre>  arrow(0, 1, 1, 2, {Arrow =&gt; {FS =&gt; 1, Angle =&gt; 1, Vent =&gt; 0.3, Size =&gt; 5}});
</pre>
<p>which draws a broad, large arrow from (0, 1) to (1, 2).</p> <h3>rect</h3>
<p>Draw a non-rotated rectangle</p>
<p>Usage: rect ( $x1, $x2, $y1, $y2 )</p>
<p>Options recognised:</p>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, COLOUR, FILLTYPE, HATCHING, LINESTYLE,  LINEWIDTH
 JUSTIFY, SCALE, PIX, PITCH, ALIGN
</pre> <h3>poly</h3>
<p>Draw a polygon</p>

<pre> Usage: poly ( $x, $y )
</pre>
<p>Options recognised:</p>
<p>The following standard options influence this command:</p>

<pre> AXIS, BORDER, COLOUR, FILLTYPE, HATCHING, LINESTYLE,  LINEWIDTH
 JUSTIFY, SCALE, PIX, PITCH, ALIGN
</pre>

<pre> # Fill with hatching in two different colours
 $x=sequence(10)/10;
 # First fill with cyan hatching
 poly $x, $x**2, {COLOR=&gt;5, FILL=&gt;3};
 hold;
 # Then do it over again with the hatching offset in phase:
 poly $x, $x**2, {COLOR=&gt;6, FILL=&gt;3, HATCH=&gt;{PHASE=&gt;0.5}};
 release;
</pre> <h3>circle</h3>
<p>Plot a circle on the display using the fill setting.</p>

<pre> Usage: circle($x, $y, $radius [, $opt]);
</pre>
<p>All arguments can alternatively be given in the options hash using the following options:</p>
<dl> 
<dt>XCenter and YCenter</dt> 
<dd>The position of the center of the circle</dd> 
<dt>Radius</dt> 
<dd>The radius of the circle.</dd>
</dl> <h3>ellipse</h3>
<p>Plot an ellipse, optionally using fill style.</p>

<pre> Usage: ellipse($x, $y, $smaj, $smin, $theta [, $opt]);
</pre>
<p>All arguments can alternatively be given in the options hash using the following options (for historical reasons the names MajorAxis and MinorAxis have been preserved though they really refer to the semi-axes):</p>
<dl> 
<dt>MajorAxis</dt> 
<dd>The semi-major axis of the ellipse - this must be defined or $smaj must be given.</dd> 
<dt>MinorAxis</dt> 
<dd>The semi-minor axis, like &quot;MajorAxis&quot; this is required or $smin must be given.</dd> 
<dt>Theta (synonym Angle)</dt> 
<dd>The orientation of the ellipse - defaults to 0.0. This is given in radians.</dd> 
<dt>XCenter and YCenter</dt> 
<dd>The coordinates of the center of the ellipse. These must be specified or $x and $y must be given.</dd> 
<dt>NPoints</dt> 
<dd>The number of points used to draw the ellipse. This defaults to 100 and might need changing in the case of very large ellipses.</dd>
</dl>
<p>The routine also recognises the same standard options as accepted by &quot;poly&quot;.</p> <h3>rectangle</h3>
<p>Draw a rectangle.</p>

<pre> Usage: rectangle($xcenter, $ycenter, $xside, $yside, [, $angle, $opt]);
</pre>
<p>This routine draws a rectangle with the chosen fill style. Internally it calls &quot;poly&quot; which is somewhat slower than &quot;pgrect&quot; but which allows for rotated rectangles as well. The routine recognises the same options as &quot;poly&quot; and in addition the following:</p>
<dl> 
<dt>XCenter and YCenter</dt> 
<dd>The position of the center of the rectangle. XCentre and YCentre are valid synonyms.</dd> 
<dt>XSide and YSide</dt> 
<dd>The length of the X and Y sides. If only one is specified the shape is taken to be square with that as the side-length, alternatively the user can set Side</dd> 
<dt>Side</dt> 
<dd>The length of the sides of the rectangle (in this case a square) - syntactic sugar for setting XSide and YSide identical. This is overridden by XSide or YSide if any of those are set.</dd> 
<dt>Angle (synonym Theta)</dt> 
<dd>The angle at which the rectangle is to be drawn. This defaults to 0.0 and is given in radians.</dd>
</dl> <h3>vect</h3>
<p>Display 2 images as a vector field</p>

<pre> Usage: vect ( $w, $x, $y, [$scale, $pos, $transform, $misval], { opt } );
        $w-&gt;vect($x,$y,[$scale,$pos,$transform,$misval], { opt });
</pre>
<p>Notes: $transform for image/cont etc. is used in the same way as the TR() array in the underlying PGPLOT FORTRAN routine but is, fortunately, zero-offset. The <b>transform()</b> routine can be used to create this ndarray.</p>
<p>This routine will plot a vector field. $x is the horizontal component and $y the vertical component. The scale factor converts between vector length units and scientific positional units. You can set the scale, position, etc. either by passing in parameters in the normal parameter list or by passing in options.</p>
<p>Options recognised:</p>

<pre>     SCALE - Set the scale factor for vector lengths.
       POS - Set the position of vectors.
             &lt;0 - vector head at coordinate
             &gt;0 - vector base at coordinate
             =0 - vector centered on the coordinate
 TRANSFORM - The pixel-to-world coordinate transform vector
   MISSING - Elements with this value are ignored.
</pre>
<p>The following standard options influence this command:</p>

<pre> ARROW, ARROWSIZE, AXIS, BORDER, CHARSIZE, COLOUR,
 LINESTYLE, LINEWIDTH,
</pre>

<pre> $x=rvals(11,11,{Centre=&gt;[5,5]});
 $y=rvals(11,11,{Centre=&gt;[0,0]});
 vect $x, $y, {COLOR=&gt;YELLOW, ARROWSIZE=&gt;0.5, LINESTYLE=&gt;dashed};
</pre> <h3>fits_vect</h3>
<p>Display a pair of 2-D ndarrays as vectors, with FITS header interpretation</p>

<pre> Usage: fits_vect ($x, $y, [$scale, $pos, $transform, $misval] )
</pre>
<p>&quot;fits_vect&quot; is to &quot;vect&quot; as &quot;fits_imag&quot; is to &quot;imag&quot;.</p> <h3>transform</h3>
<p>Create transform array for contour and image plotting</p>

<pre> $win-&gt;transform([$xdim,$ydim], $options);
</pre>
<p>(For information on coordinate transforms, try PDL::Transform.) This function creates a transform array in the format required by the image and contouring routines. You must call it with the dimensions of your image as arguments or pass these as an anonymous hash - see the example below.</p>
<dl> 
<dt>Angle</dt> 
<dd>The rotation angle of the transform, in radians. Positive numbers rotate the image clockwise on the screen.</dd> 
<dt>ImageDimensions</dt> 
<dd>The dimensions of the image the transform is required for. The dimensions should be passed as a reference to an array.</dd> 
<dt>Pixinc</dt> 
<dd>The increment in output coordinate per pixel.</dd> 
<dt>ImageCenter (or ImageCentre)</dt> 
<dd>The centre of the image as an anonymous array <b>or</b> as a scalar, in scientific coordinates. In the latter case the x and y value for the center will be set equal to this scalar. This is particularly useful in the common case when the center is (0, 0). (ImageCenter overrides RefPos if both are specified).</dd> 
<dt>RefPos (or ReferencePosition)</dt> 
<dd>If you wish to set a pixel other than the image centre to a given value, use this option. It should be supplied with a reference to an array containing 2 2-element array references, e.g.  <pre> RefPos =&gt; [ [ $xpix, $ypix ], [ $xplot, $yplot ] ]
    </pre> <p>This will label pixel &quot;($xpix,$ypix)&quot; as being at position &quot;($xplot,$yplot)&quot;. For example</p>  <pre> RefPos      =&gt; [ [100,74], [ 0, 0 ] ]
    </pre> <p>sets the scientific coordinate origin to be at the center of the (100,74) pixel coordinate. The pixel coordinates are pixel-centered, and start counting from 0 (as all good pixel coordinates should).</p> </dd>
</dl>
<p>Example:</p>

<pre>   $im = rvals(100, 100);
   $w = PDL::Graphics::PGPLOT::Window-&gt;new(Device =&gt; '/xs');
   $t = $w-&gt;transform(dims($im), {ImageCenter =&gt; 0,  Pixinc =&gt; 5});
   $w-&gt;imag($im, {Transform =&gt; $t});
</pre> <h3>tline</h3>
<p>Broadcasted line plotting</p>

<pre> $win-&gt;tline($x, $y, $options);
</pre>
<p>This is a broadcasted interface to &quot;line&quot;. This is convenient if you have a 2D array and want to plot out every line in one go. The routine will apply any options you apply in a &quot;reasonable&quot; way. In the sense that it will loop over the options wrapping over if there are less options than lines.</p>
<p>Example:</p>

<pre>  $h={Colour =&gt; ['Red', '1', 4], Linestyle =&gt; ['Solid' ,'Dashed']};
  $tx=zeroes(100,5)-&gt;xlinvals(-5,5);
  $ty = $tx + $tx-&gt;yvals;
  $win-&gt;tline($tx, $ty, $h);
</pre> <h3>tpoints</h3>
<p>A broadcasted interface to points</p>

<pre> Usage: tpoints($x, $y, $options);
</pre>
<p>This is a broadcasted interface to &quot;points&quot;. This is convenient if you have a 2D array and want to plot out every line in one go. The routine will apply any options you apply in a &quot;reasonable&quot; way. In the sense that it will loop over the options wrapping over if there are less options than lines.</p>
<p>Example:</p>

<pre>  $h={Colour =&gt; ['Red', '1', 4], Linestyle =&gt; ['Solid' ,'Dashed']};
  $tx=zeroes(100,5)-&gt;xlinvals(-5,5);
  $ty = $tx + $tx-&gt;yvals;
  tpoints($tx, $ty, $h);
</pre> <h3>tcircle</h3>
<p>A broadcasted interface to circle</p>

<pre> Usage: tcircle($x, $y, $r, $options);
</pre>
<p>This is a broadcasted interface to &quot;circle&quot;. This is convenient if you have a list of circle centers and radii and want to draw every circle in one go. The routine will apply any options you apply in a &quot;reasonable&quot; way, in the sense that it will loop over the options wrapping over if there are less options than circles.</p>
<p>Example:</p>

<pre> $x=sequence(5);
 $y=random(5);
 $r=sequence(5)/10 + 0.1;
 $h={justify =&gt; 1,Color =&gt; ['red','green','blue'], filltype =&gt; ['solid','outline','hatched','cross_hatched']};
 tcircle($x, $y, $r, $h);
</pre>
<p>Note that $x and $y must be the same size (&gt;1D is OK, though meaningless as far as &quot;tcircle&quot; is concerned). $r can be the same size as $x OR a 1-element ndarray OR a single perl scalar.</p> <h3>Text routines</h3> <h3>text</h3>
<p>Write text in a plot window at a specified position.</p>

<pre> Usage: text ($text, $x, $y [, $opt])
</pre>
<p>Options recognised:</p>
<dl> 
<dt>&quot;ANGLE&quot;</dt> 
<dd>The angle in degrees between the baseline of the text and the horisontal (increasing counter-clockwise). This defaults to 0.</dd> 
<dt>&quot;JUSTIFICATION&quot;</dt> 
<dd>The justification of the text relative to the position specified. It defaults to 0.0 which gives left-justified text. A value of 0.5 gives centered text and a value of 1.0 gives right-justified text.</dd> 
<dt>&quot;XPos&quot;, &quot;YPos&quot;, &quot;Text&quot;</dt> 
<dd>These gives alternative ways to specify the text and position.</dd> 
<dt>&quot;BackgroundColour&quot;</dt> 
<dd>This sets the background colour for the text in case an opaque background is desired. You can also use the synonyms &quot;Bg&quot; and &quot;BackgroundColor&quot;.</dd>
</dl>
<p>The following standard options influence this command:</p>

<pre>   COLOUR, CHARSIZE
</pre>

<pre>  line sequence(10), sequence(10)**2;
  text 'A parabola', 3, 9, {Justification =&gt; 1, Angle=&gt;atan2(6,1)};
</pre> <h3>legend</h3>
<p>Add a legend to a plot</p>

<pre> Usage: legend($text, $x, $y, [, $width], $opt]);
</pre>
<p>This function adds a legend to an existing plot. The action is primarily controlled by information in the options hash, and the basic idea is that $x and $y determines the upper left hand corner of the box in which the legend goes. If the width is specified either as an argument or as an option in the option hash this is used to determine the optimal character size to fit the text into part of this width (defaults to 0.5 - see the description of &quot;TextFraction&quot; below). The rest of the width is filled out with either lines or symbols according to the content of the &quot;LineStyle&quot;, &quot;Symbol&quot;, &quot;Colour&quot; and &quot;LineWidth&quot; options.</p>
<p>The local options recognised are as follows:</p>
<dl> 
<dt>&quot;Text&quot;</dt> 
<dd>An anonymous array of annotations, can also be specified directly.</dd> 
<dt>&quot;XPos&quot; and &quot;YPos&quot;</dt> 
<dd>The X and Y position of the upper left-hand corner of the text.</dd> 
<dt>&quot;Width&quot; and &quot;Height&quot;</dt> 
<dd>The width and/or height of each line (including symbol/line). This is used to determine the character size. If any of these are set to 'Automatic' the current character size will be used.</dd> 
<dt>&quot;TextFraction&quot;</dt> 
<dd>The text and the symbol/line is set inside a box. &quot;TextFraction&quot; determines how much of this box should be devoted to text. This defaults to 0.5. You can also use &quot;Fraction&quot; as a synonym to this.</dd> 
<dt>&quot;TextShift&quot;</dt> 
<dd>This option allows for fine control of the spacing between the text and the start of the line/symbol. It is given in fractions of the total width of the legend box. The default value is 0.1.</dd> 
<dt>&quot;VertSpace&quot; or &quot;VSpace&quot;</dt> 
<dd>By default the text lines are separated by one character height (in the sense that if the separation were 0 then they would lie on top of each other). The &quot;VertSpace&quot; option allows you to increase (or decrease) this gap in units of the character height; a value of 0.5 would add half a character height to the gap between lines, and -0.5 would remove the same distance. The default value is 0.</dd> 
<dt>&quot;BackgroundColour&quot;</dt> 
<dd>This sets the background colour for the text in case an opaque background is desired. You can also use the synonyms &quot;Bg&quot; and &quot;BackgroundColor&quot;.</dd>
</dl>

<pre>  line $x, $y, {Color =&gt; 'Red', LineStyle =&gt; 'Solid'};
  line $x2, $y2, {Color =&gt; 'Blue', 'LineStyle' =&gt; 'Dashed', LineWidth =&gt; 10};
  legend ['A red line', 'A blue line'], 5, 5,
      {LineStyle =&gt; ['Solid', 'Dashed'], Colour =&gt; ['Red', 'Blue']
       LineWidth =&gt; [undef, 10]}; # undef gives default.
</pre> <h3>Cursor routines</h3> <h3>cursor</h3>
<p>Interactively read cursor positions.</p>

<pre> Usage: ($x, $y, $ch, $xref, $yref) = cursor($opt)
</pre>
<p>This routine has no standard input parameters, but the type of cursor can be set by setting the option &quot;Type&quot; as a key in the anonymous hash $opt. The first three return values from the function are always defined and gives the position selected by the user and the character pressed.</p>
<p>Depending on the cursor type selected the last two arguments might also be defined and these give a reference position. For instance if the cursor is selected to be &quot;Rectangle&quot; then the reference position gives one of the corners of the rectangle and $x and $y the diagonally opposite one.</p>
<p>Options recognised:</p>
<dl> 
<dt>XRef, YRef</dt> 
<dd>The reference position to be used</dd> 
<dt>Type</dt> 
<dd>The type of cursor. This can be selected using a number between 0 and 7 as in PGPLOT, or alternatively you can specify these as, &quot;Default&quot; (0), &quot;RadialLine&quot; (1), &quot;Rectangle&quot; (2), &quot;TwoHorizontalLines&quot; (3), &quot;TwoVerticalLines&quot; (4), &quot;HorizontalLine&quot; (5), &quot;VerticalLine&quot; (6) and &quot;CrossHair&quot; (7) respectively. The default cursor is just the normal mouse cursor. <p>For the &quot;RadialLine&quot; you <i>must</i> specify the reference point, whereas for the &quot;Two(Vertical|Horizontal)Lines&quot; cursor the X or Y reference point, respectively, must be specified.</p> </dd>
</dl>
<p>To select a region on a plot, use the rectangle cursor:</p>

<pre>  ($x, $y, $ch, $xref, $yref) = cursor({Type =&gt; 'Rectangle'});
  poly pdl($x, $xref, $xref, $x, $x), pdl($y, $y, $yref, $yref, $y);
</pre>
<p>To select a region of the X-axis:</p>

<pre>  ($x1, $y1, $ch) = cursor({Type =&gt; 'VerticalLine'});
  ($x2, $y2, $ch) = cursor({Type =&gt; 'TwoVerticalLines', XRef =&gt; $x1});
</pre> <h2>Internal routines</h2> <h3>catch_signals</h3>
<p>To prevent pgplot from doing a fandango on core, we have to block interrupts during PGPLOT calls. Specifically, INT needs to get caught. These internal routines provide a mechanism for that.</p>
<p>You simply bracket any PGPLOT calls with &quot;catch_signals&quot;:</p>

<pre> catch_signals {
   ...
   pgcube($n, $x-&gt;get_dataref);
 };
</pre>
<p>and the signal_catcher will queue up any signals (like INT -- the control-C interrupt) until the end of the block.</p> <h3>_open_new_window</h3>
<p>Open a new window. This sets the window ID, which is the one used when accessing a window later using &quot;pgslct&quot;. It also sets the window name to something easily remembered if it has not been set before.</p> <h3>_setup_window</h3>
<p>This routine sets up a new window with its shape and size. This is also where the size options are actually parsed. These are then forgotten (well, they are stored in $self-&gt;{Options}) and the corresponding aspect ratio and window width is stored. See the discussion under <b>new()</b> for the logic.</p>
<p>Finally the subpanels are set up using &quot;pgsubp&quot; and colours and linewidth are adjusted according to whether we have a hardcopy device or not.</p> <h3>_status</h3>
<p>This routine checks PGPLOT's status for the window. It returns OPEN if the window is open and CLOSED if it is closed. (Windows can be closed but still exist).</p> <h3>_reopen</h3>
<p>This functions reopens a window. Since this is an internal function it does not have a lot of error-checking. Make sure the device is closed <i>before</i> calling this routine.</p>
<p>There is an unfortunate problem which pops up viz. that the window name cannot be changed at this point since we are offering that to the rest of the world. That might be sensible, but it means that the window name will not reflect the id of the window - use id() for that (this is also why we do not call &quot;open_new_window&quot; )</p> <h3>_advance_panel</h3>
<p>This routine advances one plot panel, updating the CurrentPanel as well. If the advance will proceed past the page the page will be erased. Also note that when you advance one panel the hold value will be changed.</p> <h3>_check_move_or_erase</h3>
<p>This routine is a utility routine which checks if we need to move panel, and if so will do this. It also checks if it is necessary to advance panels, and whether they need to be erased.</p> <h3>_broadcast_options</h3>
<p>This function is a cludgy utility function that expands an options hash to an array of hashes looping over options. This is mainly of use for &quot;broadcasted&quot; interfaces to standard plotting routines.</p> <h3>options</h3>
<p>Access the options used when <i>originally</i> opening the window. At the moment this is not updated when the window is changed later.</p> <h3>id</h3>
<p>Access the window ID that PGPLOT uses for the present window.</p> <h3>device</h3>
<p>This function returns the device type of the present window.</p> <h3>name</h3>
<p>Accessor to set and examine the name of a window.</p> <h3>focus</h3>
<p>Set focus for subsequent PGPLOT commands to this window.</p> <h3>info</h3>
<p>Get general information about the PGPLOT environment.</p>

<pre> @ans = $self-&gt;info( @item );
</pre>
<p>The valid values of @item are as below, where case is not important:</p>

<pre>  VERSION     - What PGPLOT version is in use.
  STATE       - The status of the output device, this is returns 'OPEN'.
                if the device is open and 'CLOSED' otherwise.
  USER        - The username of the owner of the spawning program.
  NOW         - The current date and time in the format
                'dd-MMM-yyyy hh:mm'. Most people are likely to use Perl
                functions instead.
  DEVICE    * - The current PGPLOT device or file, see also device().
  FILE      * - The filename for the current device.
  TYPE      * - And the device type for the current device.
  DEV/TYPE  * - This combines DEVICE and TYPE in a form that can be used
                as input to new.
  HARDCOPY  * - This is flag which is set to 'YES' if the current device is
                a hardcopy device and 'NO' otherwise.
  TERMINAL  * - This flag is set to 'YES' if the current device is the
                user's terminal and 'NO' otherwise.
  CURSOR    * - A flag ('YES' or 'NO') to inform whether the current device
                has a cursor.
</pre>
<p>Those items marced with a &quot;*&quot; only return a valid answer if the window is open. A question mark (&quot;?&quot;) is returned if the item is not recognised or the information is not available.</p> <h3>_extract_hash</h3>
<p>This routine takes and array and returns the first hash reference found as well as those elements that are <i>not</i> hashes. Note the latter point because all other references to hashes in the array will be lost.</p> <h3>_parse_unit</h3>
<p>Convert a unit string or number into a PGPLOT-certified length unit specification, or return undef if it won't go.</p> <h3>_parse_options</h3>
<p>This is a convenience routine for parsing a set of options. It returns both the full set of options and those that the user has set.</p> <h3>_save_status</h3>
<p>Saves the PGPLOT state so that changes to settings can be made and then the present state restored by &quot;_restore_status&quot;.</p> <h3>_restore_status</h3>
<p>Restore the PGPLOT state. See &quot;_save_status&quot;.</p> <h3>_checkarg</h3>
<p>This routine checks and optionally alters the arguments given to it.</p> <h3>_set_colour</h3>
<p>This is an internal routine that encapsulates all the nastiness of setting colours depending on the different PGPLOT colour models (although HLS is not supported).</p>
<p>The routine works in the following way:</p>
<ul> <li>At initialisation of the plot device the work colour index is set to 16. The work index is the index the routine will modify unless the user has specified something else.</li> <li>The routine should be used after standard interpretation and synonym matching has been used. So if the colour is given as input is an integer that colour index is used.</li> <li>If the colour is a reference the routine checks whether it is an &quot;ARRAY&quot; or a &quot;PDL&quot; reference. If it is not an error message is given. If it is a &quot;PDL&quot; reference it will be converted to an array ref.</li> <li>If the array has four elements the first element is interpreted as the colour index to modify and this overrules the setting for the work index used internally. Otherwise the work index is used and incremented until the maximum number of colours for the output device is reached (as indicated by &quot;pgqcol&quot;). Should you wish to change that you need to read the PGPLOT documentation - it is somewhat device dependent.</li> <li>When the array has been recognised the R,G and B colours of the user-set index or work index is set using the &quot;pgscr&quot; command and we are finished.</li> <li>If the input colour instead is a string we try to set the colour using the PGPLOT routine &quot;pgscrn&quot; with no other error-checking. This should be ok, as that routine returns a rather sensible error-message.</li>
</ul> <h3>_standard_options_parser</h3>
<p>This internal routine is the default routine for parsing options. This routine deals with a subset of options that most routines will accept.</p> <h3>_image_xyrange</h3>
<p>Given a PGPLOT tr matrix and an image size, calculate the data world coordinates over which the image ranges. This is used in &quot;imag&quot; and &quot;cont&quot;. It keeps track of the required half-pixel offset to display images properly -- eg feeding in no tr matrix at all, nx=20, and ny=20 will will return (-0.5,19.5,-0.5,19.5). It also checks the options hash for XRange/YRange specifications and, if they are present, it overrides the appropriate output with the exact ranges in those fields.</p> <h3>_FITS_tr</h3>
<p>Given a FITS image, return the PGPLOT transformation matrix to convert pixel coordinates to scientific coordinates. Used by &quot;fits_imag&quot;, &quot;fits_rgbi&quot;, and &quot;fits_cont&quot;, but may come in handy for other methods.</p>

<pre>  my $tr = _FITS_tr( $win, $img );
  my $tr = _FITS_tr( $win, $img, $opts );
</pre>
<p>The return value ($tr in the examples above) is the same as returned by the <b>transform()</b> routine, with values set up to convert the pixel to scientific coordinate values for the two-dimensional image $img. The $opts argument is optional and should be a HASH reference; currently it only understands one key (any others are ignored):</p>

<pre>  WCS =&gt; undef (default), &quot;&quot;, or &quot;A&quot; to &quot;Z&quot;
</pre>
<p>Both the key name and value are case insensitive. If left as &quot;undef&quot; or &quot;&quot; then the primary coordinate mapping from the header is used, otherwise use the additional WCS mapping given by the appropriate letter. We make <b>no</b> checks that the given mapping is available; the routine falls back to the unit mapping if the specified system is not available.</p>
<p>The WCS option has only been tested on images from the Chandra X-ray satellite (&lt;http://chandra.harvard.edu/&gt;) created by the CIAO software package (&lt;http://cxc.harvard.edu/ciao/&gt;), for which you should set &quot;WCS =&gt; &quot;P&quot;&quot; to use the &quot;PHYSICAL&quot; coordinate system.</p>
<p>See &lt;http://fits.cv.nrao.edu/documents/wcs/wcs.html&gt; for further information on the Representation of World Coordinate Systems in FITS.</p> <h2>INTERNAL</h2>
<p>The coding tries to follow reasonable standards, so that all functions starting with an underscore should be considered as internal and should not be called from outside the package. In addition most routines have a set of options. These are encapsulated and are not accessible outside the routine. This is to avoid collisions between different variables.</p> <h2>AUTHOR</h2>
<p>Karl Glazebrook [kgb@aaoepp.aao.gov.au] modified by Jarle Brinchmann (jarle@astro.ox.ac.uk) who is also responsible for the OO interface, docs mangled by Tuomas J. Lukka (lukka@fas.harvard.edu) and Christian Soeller (c.soeller@auckland.ac.nz). Further contributions and bugfixes from Kaj Wiik, Doug Burke, Craig DeForest, and many others.</p>
<p>All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>

---
title: "Chart::Gnuplot(3)"
name: "chart-gnuplot"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-gnuplot/"
description: "Chart::Gnuplot – Plot graph using Gnuplot in Perl on the fly"
---

<p>Chart::Gnuplot – Plot graph using Gnuplot in Perl on the fly</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chart::Gnuplot;
    
    # Data
    my @x = (-10 .. 10);
    my @y = (0 .. 20);
    
    # Create chart object and specify the properties of the chart
    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; "fig/simple.png",
        title  =&gt; "Simple testing",
        xlabel =&gt; "My x-axis label",
        ylabel =&gt; "My y-axis label",
        ....
    );
    
    # Create dataset object and specify the properties of the dataset
    my $dataSet = Chart::Gnuplot::DataSet-&gt;new(
        xdata =&gt; \@x,
        ydata =&gt; \@y,
        title =&gt; "Plotting a line from Perl arrays",
        style =&gt; "linespoints",
        ....
    );
    
    # Plot the data set on the chart
    $chart-&gt;plot2d($dataSet);
    
    ##################################################
    
    # Plot many data sets on a single chart
    $chart-&gt;plot2d($dataSet1, $dataSet2, ...);</code></pre><h2>DESCRIPTION</h2>
<p>This Perl module is to plot graphs uning GNUPLOT on the fly. In order to use this module, gnuplot need to be installed. If image format other than PS and EPS is required to generate, it is recommended to install the convert program of ImageMagick as well. Please refer to &quot;MECHANISM OF THIS MODULE&quot; for details.</p>
<p>To plot chart using Chart::Gnuplot, a chart object and at least one dataset object are required. Information about the chart such as output file, chart title, axes labels and so on is specified in the chart object. Dataset object contains information about the dataset to be plotted, including source of the data points, dataset label, color used to plot and more.</p>
<p>After chart object and dataset object(s) are created, the chart can be plotted using the plot2d, plot3d or multiplot method of the chart object, e.g.</p>

<pre>    # $chart is the chart object
    $chart-&gt;plot2d($dataSet1, $dataSet2, ...);
</pre>
<p>To illustate the features of Chart::Gnuplot, the best way is to show by examples. A lot of examples can be found in SourceForge &lt;http://chartgnuplot.sourceforge.net&gt;.</p> <h2>MECHANISM OF THIS MODULE</h2>
<p>Casual users may skip this session.</p>
<p>When the plotting method (e.g. plot2d) is called, Chart::Gnuplot would generate a Gnuplot script based on the information in the chart object and dataset object. Then it would call the Gnuplot program. Unless specified explicitly in terminal of the Chart object, Chart::Gnuplot would by default generate the image in PS format first and then convert the image (by ImageMagick) based on the extension of the filename. The rationale of this approach is that the postscript terminal is so far the best developed teriminal and so this would let users to enjoy the power of Gnuplot as much as possible.</p>
<p>Because the default terminal is postscript, if ImageMagick is not installed, you would always need to specify the terminal if the output format is not PS (or EPS).</p>
<p>On the other hand, for some image formats, e.g. mousing supported SVG, which ImageMagick cannot be converted to, the terminal must be set explicitly (e.g., &quot;svg mousing&quot; in this case).</p> <h2>CHART OBJECT</h2>
<p>The chart object can be initiated by the c&lt;new&gt; method. Properties of the chart may be specified optionally when the object is initiated:</p>

<pre>    my $chart = Chart::Gnuplot-&gt;new(%options);
</pre> <h3>Chart Options</h3>
<p><i>output</i></p>
<p>Output file of the graph. E.g.</p>

<pre>    output =&gt; &quot;fig/chart.png&quot;,
</pre>
<p>By default, the image format is detected automatically by the extension of the filename. (Please refer to &quot;MECHANISM OF THIS MODULE&quot; for details). However, it can also be changed manually by the terminal option or the format conversion methods such as convert and png.</p>
<p>Some of image formats that can be detected automatically are:</p>

<pre>    bmp  : Microsoft Windows bitmap
    epdf : Encapsulated Portable Document Format
    epi  : Encapsulated PostScript Interchange format
    eps  : Encapsulated PostScript
    gif  : Graphics Interchange Format
    jpg  : Joint Photographic Experts Group JFIF format
    pdf  : Portable Document Format
    png  : Portable Network Graphics
    ppm  : Portable Pixmap Format
    ps   : PostScript file
    psd  : Adobe Photoshop bitmap file
    xpm  : X Windows system pixmap
</pre>
<p>If the filename has no extension, postscipt format will be output.</p>
<p><i>title</i></p>
<p>Title of the chart. E.g.,</p>

<pre>    title =&gt; &quot;Chart title&quot;
</pre>
<p>Properties of the chart title can be specified in hash. E.g.,</p>

<pre>    title =&gt; {
        text =&gt; &quot;Chart title&quot;,
        font =&gt; &quot;arial, 20&quot;,
        ....
    }
</pre>
<p>Supported properties are:</p>

<pre>    text     : title in plain text
    font     : font face (and optionally font size)
    color    : font color
    offset   : offset relative to the default position
    enhanced : title contains subscript/superscipt/greek? (on/off)
</pre>
<p>Default values would be used for properties not specified. These properties has no effect on the main title of the multi-chart (see multiplot).</p>
<p><i>xlabel, ylabel, zlabel</i></p>
<p>Label of the x-axis, y-axis and z-axis. E.g.</p>

<pre>    xlabel =&gt; &quot;Bottom axis label&quot;
</pre>
<p>Properties of the axis label can be specified in hash, similar to the chart title. Supported properties are:</p>

<pre>    text     : title in plain text
    font     : font face (and optionally font size)
    color    : font color
    offset   : offset relative to the default position
    rotate   : rotation in degrees
    enhanced : title contains subscript/superscipt/greek? (on/off)
</pre>
<p><i>x2label, y2label</i></p>
<p>Label of the secondary x-axis (displayed on the top of the graph) and the secondary y-axis (displayed on the right of the graph). See xlabel.</p>
<p><i>xrange, yrange, zrange</i></p>
<p>Range of the x-axis, y-axis and z-axis in the plot, e.g.</p>

<pre>    xrange =&gt; [0, &quot;pi&quot;]
</pre>
<p>would make the plot from x = 0 to x = 3.14159...</p>
<p><i>x2range, y2range</i></p>
<p>Range of the secondary (top horizontal and right vertical) axes of the plot. See &quot;xrange, yrange, zrange&quot;.</p>
<p><i>trange, urange, vrange</i></p>
<p>Range of the parametric parameter (t for 2D plots, while u and v for 3D plots). See &quot;xrange, yrange, zrange&quot;.</p>
<p><i>xtics, ytics, ztics</i></p>
<p>The tics and tic label on the x-axis, y-axis and z-axis. E.g.</p>

<pre>   xtics =&gt; {
      labels   =&gt; [-10, 15, 20, 25],
      labelfmt =&gt; &quot;%3f&quot;,
      ....
   }
</pre>
<p>If you set this to &quot;undef&quot;. E.g.,</p>

<pre>    xtics =&gt; undef
</pre>
<p>Then this option will be explicitly <i>unset</i> and the chart will have not have tic marks on the specified axis.</p>
<p>Supported properties are:</p>

<pre>    labels    : the locations of the tic labels
    start     : the starting value for manually-specified range
        incr      : the increment for manually-specified range
        end       : the ending value for manually-specified range
    labelfmt  : format of the labels
    font      : font of the labels
    fontsize  : font size of the lebals
    fontcolor : font color of the label
    offset    : position of the tic labels shifted from its default
    rotate    : rotation of the tic labels
    length    : length of the tics
    along     : where the tics are put (axis/border)
    minor     : number of minor tics between adjacant major tics
    mirror    : turn on and off the tic label of the secondary axis. No effect
              : for C&lt;ztics&gt; (on/off)
</pre>
<p><i>x2tics, y2tics</i></p>
<p>The tics and tic label of the secondary axes. See &quot;xtics, ytics, ztics&quot;.</p>
<p><i>legend</i></p>
<p>Legend describing the plots. Supported properties are:</p>

<pre>    position : position of the legend
    width    : number of character widths to be added or subtracted to the
             : region of the legend
    height   : number of character heights to be added or subtracted to the
             : region of the legend
    align    : alignment of the text label. Left or right (default)
    order    : order of the keys
    title    : title of the legend
    sample   : format of the sample lines
    border   : border of the legend
</pre>
<p>See border for the available options of border</p>
<p>E.g.</p>

<pre>    legend =&gt; {
       position =&gt; &quot;outside bottom&quot;,
       width    =&gt; 3,
       height   =&gt; 4,
       align    =&gt; &quot;right&quot;,
       order    =&gt; &quot;horizontal reverse&quot;,
       title    =&gt; &quot;Title of the legend&quot;,
       sample   =&gt; {
           length   =&gt; 3,
           position =&gt; &quot;left&quot;,
           spacing  =&gt; 2,
       },
       border   =&gt; {
           linetype =&gt; 2,
           width    =&gt; 1,
           color    =&gt; &quot;blue&quot;,
       },
    }
</pre>
<p><i>timeaxis</i></p>
<p>Specify the axes of which the tic labels are date/time string. Possible values are combinations of &quot;x&quot;, &quot;y&quot;, &quot;x2&quot;, and &quot;y2&quot; joined by &quot;,&quot;. E.g.</p>

<pre>    timeaxis =&gt; &quot;x, y2&quot;
</pre>
<p>means that the x-axis and y2-axis are data/time axes.</p>
<p><i>border</i></p>
<p>Border of the graph. Properties supported are:</p>

<pre>    sides    : sides on which border is displayed
    linetype : line type
    width    : line width
    color    : line coler
</pre>
<p>E.g.</p>

<pre>    border =&gt; {
        sides    =&gt; &quot;bottom, left&quot;,
        linetype =&gt; 3,
        width    =&gt; 2,
        color    =&gt; '#ff00ff',
    }
</pre>
<p>&quot;sides&quot; tells which side(s) will be displayed. Default is all four borders for 2D plots, and four bottom and left vertial borders for 3D plots. Acceptable valurs are the 12-bit code (see the Gnuplot manual) or the following names:</p>

<pre>    bottom
    left
    top
    right
    bottom left front
    bottom left back
    bottom right front
    bottom right back
    left vertical
    right vertical
    front vertical
    back vertical
    top left front
    top left back
    top right front
    top right back
</pre>
<p>If you set this to &quot;undef&quot;. E.g.,</p>

<pre>    border =&gt; undef
</pre>
<p>Then this option will be explicitly <i>unset</i> and the chart will have not have any border.</p>
<p><i>grid</i></p>
<p>Major grid lines. E.g.</p>

<pre>    grid =&gt; {
        linetype =&gt; 'dash',
        width    =&gt; 2,
        ....
    }
</pre>
<p>Supported properties are:</p>

<pre>    linetype : line type of the grid lines (default: dot)
    width    : line width (defaulr: 0)
    color    : line color (default: black)
    xlines   : whether the vertical grid lines are drawn (on/off)
    ylines   : whether the horizontal grid lines are drawn (on/off)
</pre>
<p><i>tmargin, bmargin</i></p>
<p>Top and bottom margin (in character height). This option has no effect in 3D plots. E.g.</p>

<pre>    tmargin =&gt; 10
</pre>
<p><i>lmargin, rmargin</i></p>
<p>Left amd right margin (in character width). This option has no effect in 3D plots. See &quot;tmargin, bmargin&quot;.</p>
<p><i>orient</i></p>
<p>Orientation of the image. Possible values are &quot;lanscape&quot; (default) and &quot;portrait&quot;. E.g.</p>

<pre>    orient =&gt; &quot;portrait&quot;
</pre>
<p><i>imagesize</i></p>
<p>Size (length and height) of the image relative to the default. E.g.</p>

<pre>    imagesize =&gt; &quot;0.8, 0.5&quot;
</pre>
<p><i>size</i></p>
<p>Size of the plot relative to the chart size. This is useful in some multi-plot such as inset chart. E.g.</p>

<pre>    size =&gt; &quot;0.5, 0.4&quot;
</pre>
<p><i>origin</i></p>
<p>Origin of the chart. This is useful in some multi-plot such as inset chart. E.g.</p>

<pre>    origin =&gt; &quot;0.1, 0.5&quot;
</pre>
<p><i>timestamp</i></p>
<p>Time stamp of the plot. To place the time stamp with default setting,</p>

<pre>    timestamp =&gt; 'on'
</pre>
<p>Properties of the time stamp (such as date-time format) can also be set, e.g.</p>

<pre>    timestamp =&gt; {
       fmt    =&gt; '%d/%m/%y %H:%M',
       offset =&gt; &quot;10,-3&quot;,
       font   =&gt; &quot;Helvetica&quot;,
    }
</pre>
<p>Supported properties are:</p>

<pre>    fmt    : date-time format
    offset : offset relative to the default position
    font   : font face (and optionally font size)
</pre>
<p><i>bg</i></p>
<p>Background color of the chart. This option has no effect in the sub-chart of multiplot. E.g. to give the chart a yellow background,</p>

<pre>    bg =&gt; &quot;yellow&quot;
</pre>
<p>Properties can be specified in hash. E.g.,</p>

<pre>    bg =&gt; {
        color   =&gt; &quot;yellow&quot;,
        density =&gt; 0.2,
    }
</pre>
<p>Supported properties are:</p>

<pre>    color   : color (name ot RRGGBB value)
    density : density of the coloring
</pre>
<p><i>plotbg</i></p>
<p>Background color of the plot area. This option has no effect in 3D plots. See bg for supported properties.</p>
<p><i>gnuplot</i></p>
<p>The path of Gnuplot executable. This option is useful if you are using Windows or have multiple versions of Gnuplot installed. E.g.,</p>

<pre>    gnuplot =&gt; &quot;C:\Program Files\...\gnuplot\bin\wgnuplot.exe&quot;   # for Windows
</pre>
<p><i>convert</i></p>
<p>The path of convert executable of ImageMagick. This option is useful if you have multiple convert executables.</p>
<p><i>terminal</i></p>
<p>The terminal driver that Gnuplot uses. E.g.,</p>

<pre>    terminal =&gt; 'svg mousing'
</pre>
<p>The default value is &quot;postscript enhanced color&quot;. Terminal is not necessarily related to the output image format. E.g., you may use gif terminal and then convert the image format to jpg by the <b>convert()</b> method.</p> <h3>Chart Options Not Mentioned Above</h3>
<p>If Chart::Gnuplot encounters options not mentions above, it would convert them to Gnuplot set statements. E.g. if the chart object is</p>

<pre>    $chart = Chart::Gnuplot-&gt;new(
        ...
        foo =&gt; &quot;FOO&quot;,
    );
</pre>
<p>the generated Gnuplot statements would be:</p>

<pre>    ...
    set foo FOO
</pre>
<p>This mechanism lets Chart::Gnuplot support many features not mentioned above (such as &quot;cbrange&quot;, &quot;samples&quot;, &quot;view&quot; and so on).</p> <h3>Chart Methods</h3>
<p><i>new</i></p>

<pre>    my $chart = Chart::Gnuplot-&gt;new(%options);
</pre>
<p>Constructor of the chart object. If no option is specified, default values would be used. See &quot;Chart Options&quot; for available options.</p>
<p><i>set</i></p>
<p>General set methods for arbitrary number of options.</p>

<pre>    $chart-&gt;set(%options);
</pre>
<p>E.g.</p>

<pre>    $chart-&gt;set(view =&gt; '30,60');
</pre>
<p>will be translated to the Gnuplot statement</p>

<pre>    set view 30,60
</pre>
<p><i>plot2d</i></p>

<pre>    $chart-&gt;plot2d(@dataSets);
</pre>
<p>Plot the data sets in a 2D chart. Each dataset is represented by a dataset object.</p>
<p><i>plot3d</i></p>

<pre>    $chert-&gt;plot3d(@dataSets);
</pre>
<p>Plot the data sets in a 3D chart. Each dataset is represented by a dataset object.</p>
<p><i>multiplot</i></p>

<pre>    $chart-&gt;multiplot(@charts);
</pre>
<p>Plot multiple charts in the same image.</p>
<p><i>animate</i></p>
<p>Create animated gif. E.g.</p>

<pre>    # Create (main) chart object
    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; &quot;animate.gif&quot;,
    );
    # Add frames to the (main) chart object
    my $T = 30; # number of frames
    my @c;
    for (my $i = 0; $i &lt; $T; $i++)
    {
        $c[$i] = Chart::Gnuplot-&gt;new(xlabel =&gt; 'x');
        my $ds = Chart::Gnuplot::DataSet-&gt;new(
            func =&gt; &quot;sin($i*2*pi/$T + x)&quot;,
        );
        $c[$i]-&gt;add2d($ds);
    }
    # Create animation
    $chart-&gt;animate(
        charts =&gt; \@c,
        delay  =&gt; 10,   # delay 0.1 sec between successive images
    );
</pre>
<p>Supported properties are:</p>

<pre>    charts : chart sequence used to create the animation
    delay  : delay (in units of 0.01 second) between successive images, default
           : value is 5
</pre>
<p>See add2d and add3d.</p>
<p><i>add2d</i></p>
<p>Add a 2D dataset to a chart without plotting it out immediately. Used with &quot;multiplot&quot; or &quot;animate&quot;.</p>
<p><i>add3d</i></p>
<p>Add a 3D dataset to a chart without plotting it out immediately. Used with &quot;multiplot&quot; or &quot;animate&quot;.</p>
<p><i>label</i></p>
<p>Add an arbitrary text label. e.g.,</p>

<pre>    $chart-&gt;label(
        text       =&gt; &quot;This is a label&quot;,
        position   =&gt; &quot;0.2, 3 left&quot;,
        offset     =&gt; &quot;2,2&quot;,
        rotate     =&gt; 45,
        font       =&gt; &quot;arial, 15&quot;,
        fontcolor  =&gt; &quot;dark-blue&quot;,
        pointtype  =&gt; 3,
        pointsize  =&gt; 5,
        pointcolor =&gt; &quot;blue&quot;,
    );
</pre>
<p>Supported properties are:</p>

<pre>    text       : label text
    position   : position of the label
    offset     : offset relative to the default position
    rotate     : rotation in degrees
    font       : font face (and optionally font size)
    fontcolor  : color of the text
    pointtype  : point type
    pointsize  : point size
    pointcolor : point color
</pre>
<p><i>arrow</i></p>
<p>Draw arbitrary arrow. e.g.,</p>

<pre>    $chart-&gt;arrow(
        from     =&gt; &quot;0,2&quot;,
        to       =&gt; &quot;0.3,0.1&quot;,
        linetype =&gt; 'dash',
        width    =&gt; 2,
        color    =&gt; &quot;dark-blue&quot;,
        head     =&gt; {
            size  =&gt; 2,
            angle =&gt; 30,
        },
    );
</pre>
<p>Supported properties are:</p>

<pre>    from     : starting position
    to       : ending position (position of the arrow head)
    rto      : ending position relative to the starting position
    linetype : line type
    width    : line width
    color    : color
    head     : arrow head
</pre>
<p>Supported properties of the arrow head are:</p>

<pre>    size      : size of the head
    angle     : angle (in degree) between the arrow and the head branch
    direction : head direction ('back', 'both' or 'off')
</pre>
<p><i>line</i></p>
<p>Draw arbitrary straight line. e.g.,</p>

<pre>    $chart-&gt;line(
        from     =&gt; &quot;0,2&quot;,
        to       =&gt; &quot;0.3,0.1&quot;,
        linetype =&gt; 'dash',
        width    =&gt; 2,
        color    =&gt; &quot;dark-blue&quot;,
    );
</pre>
<p>Supported properties are:</p>

<pre>    from     : starting position
    to       : ending position (position of the arrow head)
    rto      : ending position relative to the starting position
    linetype : line type
    width    : line width
    color    : color
</pre>
<p><i>rectangle</i></p>
<p>Draw arbitrary rectangle. e.g.,</p>

<pre>    $chart-&gt;rectangle(
        from =&gt; &quot;screen 0.2, screen 0.2&quot;,
        to   =&gt; &quot;screen 0.4, screen 0.4&quot;,
        fill =&gt; {
            density =&gt; 0.2,
            color   =&gt; &quot;#11ff11&quot;,
        },
        border    =&gt; {color =&gt; &quot;blue&quot;},
        linewidth =&gt; 3,
        layer     =&gt; 'front',
        index     =&gt; 1,
    );
</pre>
<p>Most properties of a rectangle can be classified into location, dimension, filling and border. Location and dimension of the rectangle can be specified by &quot;from&quot; and &quot;to&quot;, or &quot;from&quot; and &quot;rto&quot;, or &quot;at&quot;, &quot;width&quot; and &quot;height&quot;. Filling can be specified by &quot;color&quot; and &quot;density&quot;, or &quot;pattern&quot;. Border has only one property &quot;color&quot; so far. Besides, &quot;linewidth&quot; controls the line width of the border as well as the filling pattern. The layer that the rectangle is drawn is set by &quot;layer&quot;. The &quot;index&quot; is a tag of the rectangle, which usually can be omitted.</p>
<p><i>ellipse</i></p>
<p>Draw arbitrary ellipse. e.g.,</p>

<pre>    $chart-&gt;ellipse(
        at     =&gt; &quot;screen 0.2, screen 0.2&quot;,
        width  =&gt; 0.2,
        height =&gt; 0.5
        fill   =&gt; {pattern =&gt; 2},
        border =&gt; {color =&gt; &quot;blue&quot;},
    );
</pre>
<p>The properties of &quot;ellipse&quot; is the same as those of rectangle, except that its location and dimension must be set by &quot;at&quot;, &quot;width&quot; and &quot;height&quot;.</p>
<p><i>circle</i></p>
<p>Draw arbitrary circle. e.g.,</p>

<pre>    $chart-&gt;circle(
        at    =&gt; &quot;screen 0.2, screen 0.2&quot;,
        size  =&gt; 0.5
        fill  =&gt; {pattern =&gt; 2},
        layer =&gt; 'behind',
    );
</pre>
<p>The properties of &quot;circle&quot; is the same as those of rectangle, except that its location and dimension must be set by &quot;at&quot;, &quot;width&quot; and &quot;height&quot;.</p>
<p><i>polygon</i></p>
<p>Draw arbitrary polygon. e.g.,</p>

<pre>    $chart-&gt;polygon(
        vertices =&gt; [
            &quot; 0,  0.2&quot;,
            &quot;-2, -0.2&quot;,
            {to  =&gt; &quot;2, -0.3&quot;},
            {rto =&gt; &quot;0, 0.3&quot;},
        ],
        fill   =&gt; {pattern =&gt; 2},
        border =&gt; {color =&gt; &quot;blue&quot;},
    );
</pre>
<p>The location and dimension of the polygon are specified by an array of &quot;vertices&quot;. Except &quot;border&quot;, &quot;pattern&quot; of &quot;fill&quot;, &quot;index&quot; and &quot;layer&quot;, other properties of rectangle is not supported.</p>
<p><i>copy</i></p>
<p>Copy the chart object. This method is especially useful when you want to copy a chart with highly customized format. E.g.</p>

<pre>    my $chart = Chart::Gnuplot-&gt;new(
        ...
    );
    # $copy is a copy of $chart
    my $copy = $chart-&gt;copy;
</pre>
<p>You may also make multiple copies . E.g.</p>

<pre>    my @copies = $chart-&gt;copy(10);  # make 10 copies
</pre>
<p><i>convert</i></p>
<p>Convert the image format by ImageMagick, e.g.</p>

<pre>    $chart-&gt;convert('png');
</pre>
<p><i>png</i></p>

<pre>    $chart-&gt;png;
</pre>
<p>Change the image format to PNG.</p>
<p><i>gif</i></p>

<pre>    $chart-&gt;gif;
</pre>
<p>Change the image format to GIF.</p>
<p><i>jpg</i></p>

<pre>    $chart-&gt;jpg;
</pre>
<p>Change the image format to JPEG.</p>
<p><i>ps</i></p>

<pre>    $chart-&gt;ps;
</pre>
<p>Change the image format to postscript.</p>
<p><i>pdf</i></p>

<pre>    $chart-&gt;pdf
</pre>
<p>Change the image format to PDF.</p>
<p><i>command</i></p>

<pre>    $chart-&gt;command($gnuplotCommand);
</pre>
<p>Add a gnuplot command. This method is useful for the Gnuplot features that have not yet implemented.</p>

<pre>    $chart-&gt;command(\@gnuplotCommands);
</pre>
<p>Add a list of gnuplot commands.</p>
<p><i>execute</i></p>
<p>Execute Gnuplot. Normally users do not need to call this method directly because this method would be called automatically by other methods such as plot2d, multiplot and animate.</p> <h2>DATASET OBJECT</h2>
<p>The dataset object can be initiated by the &quot;new&quot; method. Properties of the dataset may be specified optionally when the object is initiated:</p>

<pre>    my $dataset = Chart::Gnuplot::DataSet-&gt;new(%options);
</pre>
<p>The data source of the dataset can be specified by either one of the following ways:</p>
<dl> 
<dt>1. Arrays of x values, y values and z values (in 3D plots) of the data points.</dt> 
 
<dt>2. Array of data points. Each point is specified as an array of x, y, z coordinates</dt> 
 
<dt>3. Data file.</dt> 
 
<dt>4. Mathematical expression (for a function).</dt> 

</dl> <h3>Dataset Options</h3>
<p><i>xdata, ydata, zdata</i></p>
<p>The x, y, z values of the data points. E.g.</p>

<pre>    xdata =&gt; \@x
</pre>
<p>If &quot;xdata&quot; is omitted but &quot;ydata&quot; is defined, the integer index starting from 0 would be used for &quot;xdata&quot;.</p>
<p><i>points</i></p>
<p>Data point matrix of the format [[x1,y1], [x2,y2], [x3,y3], ...]</p>

<pre>    points =&gt; \@points
</pre>
<p><i>datafile</i></p>
<p>Input data file</p>

<pre>    datafile =&gt; $file
</pre>
<p>The data files are assumed to be space-separated, with each row corresponding to one data point. Lines beginning with &quot;#&quot; are considered as comments and would be ignored. Other formats are not supported at this moment.</p>
<p><i>func</i></p>
<p>Mathematical function to be plotted. E.g.</p>

<pre>    func =&gt; &quot;sin(x)*x**3&quot;
</pre>
<p>Supported functions:</p>

<pre>    abs(x)       : absolute value
    acos(x)      : inverse cosine
    acosh(x)     : inverse hyperbolic cosine
    arg(x)       : complex argument
    asin(x)      : inverse sine
    asinh(x)     : inverse hyperbolic sine
    atan(x)      : inverse tangent
    atanh(x)     : inverse hyperbolic tangent
    besj0(x)     : zeroth order Bessel function of the first kind
    besj1(x)     : first order Bessel function of the first kind
    besy0(x)     : zeroth order Bessel function of the second kind
    besy1(x)     : first order Bessel function of the second kind
    ceil(x)      : ceiling function
    cos(x)       : cosine
    cosh(x)      : hyperbolic cosine
    erf(x)       : error function
    erfc(x)      : complementary error function
    exp(x)       : expontial function
    floor(x)     : floor function
    gamma(x)     : gamma function
    ibeta(a,b,x) : incomplete beta function
    inverf(x)    : inverse error function
    igamma(a,x)  : incomplete gamma function
    imag(x)      : imaginary part
    invnorm(x)   : inverse normal distribution function
    int(x)       : integer part
    lambertw(x)  : Lambert W function
    lgamma(x)    : log gamma function
    log(x)       : natural logarithm
    log10(x)     : common logarithm
    norm(x)      : normal distribution function
    rand(x)      : pseudo random number
    real(x)      : real part
    sgn(x)       : sign function
    sin(x)       : sine
    sinh(x)      : hyperbolic sine
    sqrt(x)      : square root
    tan(x)       : tangent
    tanh(x)      : hyperbolic tangent
</pre>
<p>Please see the Gnuplot manual for updated information.</p>
<p>Supported mathematical constants:</p>

<pre>    pi : the circular constant 3.14159...
</pre>
<p>Supported arithmetic operators:</p>

<pre>    addition           : +
    division           : /
    exponentiation     : **
    factorial          : !
    modulo             : %
    multiplication     : *
    subtraction        : -, e.g., 1-2
    unary minus        : -, e.g., -1
</pre>
<p>Supported logical operations:</p>

<pre>    and                      : &amp;&amp;
    complement               : ~
    equality                 : ==
    greater than             : &gt;
    greater than or equal to : &gt;=
    inequality               : !=
    less than                : &lt;
    less than or equal to    : &lt;= 
    negation                 : !
    or                       : ||
    if ... than else ...     : ?:, e.g., a ? b : c
</pre>
<p>Parametric functions may be represented as hash. E.g.</p>

<pre>    func =&gt; {x =&gt; 'sin(t)', y =&gt; 'cos(t)'}
</pre>
<p>will draw a circle.</p>
<p><i>title</i></p>
<p>Title of the dataset (shown in the legend).</p>
<p><i>style</i></p>
<p>The plotting style for the dataset, including</p>

<pre>    lines          : join adjacent points by straight lines
    points         : mark each points by a symbol
    linespoints    : both &quot;lines&quot; and &quot;points&quot;
    dots           : dot each points. Useful for large datasets
    impluses       : draw a vertical line from the x-axis to each point
    steps          : join adjacent points by steps
    boxes          : draw a centered box from the x-axis to each point
    xerrorbars     : &quot;dots&quot; with horizontal error bars
    yerrorbars     : &quot;dots&quot; with vertical error bars
    xyerrorbars    : both &quot;xerrorbars&quot; and &quot;yerrorbars&quot;
    xerrorlines    : &quot;linespoints&quot; with horizontal error bars
    yerrorlines    : &quot;linespoints&quot; with vertical error bars
    xyerrorlines   : both &quot;xerrorlines&quot; and &quot;yerrorlines&quot;
    boxerrorbars   : &quot;boxes&quot; with &quot;yerrorbars&quot;
    boxxyerrorbars : use rectangles to represent the data with errors
    financebars    : finance bars for open, high, low and close price
    candlesticks   : candle sticks for open, high, low and close price
    hbars          : horizontal bars (experimental)
    hlines         : horizontal lines (experimental)
    vectors        : arrows
    circles        : circles, for say, bubble charts
    histograms     : for plotting histograms
</pre>
<p>&quot;hbars&quot; and &quot;hlines&quot; are available only if the data is input from &quot;points&quot; or &quot;(x,y)data&quot;.</p>
<p><i>color</i></p>
<p>Color of the dataset in the plot. Can be a named color or RBG (#RRGGBB) value. The supported color names can be found in the file <i>doc/colors.txt</i> in the distribution. E.g.</p>

<pre>    color =&gt; &quot;#99ccff&quot;
</pre>
<p>is equivalent to</p>

<pre>    color =&gt; &quot;dark-red&quot;
</pre>
<p><i>width</i></p>
<p>Line width used in the plot. The default width is 1.</p>
<p><i>linetype</i></p>
<p>Line type. Can be an integer or line type name. The supported line type names can be found in the file <i>doc/linetypes.txt</i> in the distribution. E.g.</p>

<pre>    linetype =&gt; 3
</pre>
<p>is equivalent to</p>

<pre>    linetype =&gt; 'dash'
</pre>
<p>Note: the line type may not be displayed as the name if &quot;terminal&quot; is set and is not postscript.</p>
<p><i>pointtype</i></p>
<p>Point type. Can be an integer or point type name. The supported point type names can be found in the file <i>doc/pointtypes.txt</i> in the distribution. E.g.</p>

<pre>    pointtype =&gt; 64
</pre>
<p>is equivalent to</p>

<pre>    pointtype =&gt; 'square'
</pre>
<p>Note: the point type may not be displayed as the name if &quot;terminal&quot; is set and is not postscript.</p>
<p><i>pointsize</i></p>
<p>Point size of the plot. E.g.</p>

<pre>    pointsize =&gt; 3
</pre>
<p>The default point size is 1.</p>
<p><i>fill</i></p>
<p>Filling the boxes. Has effect only on plotting styles with boxes, such as &quot;boxes&quot;, &quot;boxxyerrorbars&quot; and &quot;financebars&quot;. To fill with pattern,</p>

<pre>    fill =&gt; {
        pattern =&gt; 1,
    }
</pre>
<p>&quot;pattern&quot; may be an interger from 0 (no filling) to 7.</p>
<p>To fill with solid,</p>

<pre>    fill =&gt; {
        color   =&gt; '#33bb33',
        density =&gt; 0.2,
    }
</pre>
<p>&quot;color&quot; may be named color or RGB (#RRGGBB). &quot;density&quot; may be a real number from 0 (empty) to 1.</p>
<p><i>border</i></p>
<p>Border of the boxes. Has effect only on plotting styles with boxes and if &quot;fill&quot; is set. &quot;color&quot; (either named color or RGB) is the only supported property. E.g.</p>

<pre>    border =&gt; {
        color =&gt; 'blue',
    }
</pre>
<p><i>axes</i></p>
<p>Axes used in the plot. Possible values are &quot;x1y1&quot;, &quot;x1y2&quot;, &quot;x2y1&quot; and &quot;x2y2&quot;.</p>
<p><i>timefmt</i></p>
<p>Time format of the input data. The valid format are:</p>

<pre>    %d : day of the month, 1-31
    %m : month of the year, 1-12
    %y : year, 2-digit, 0-99
    %Y : year, 4-digit
    %j : day of the year, 1-365
    %H : hour, 0-24
    %M : minute, 0-60
    %s : seconds since the Unix epoch (1970-01-01 00:00 UTC)
    %S : second, 0-60
    %b : name of the month, 3-character abbreviation
    %B : name of the month
</pre>
<p><i>smooth</i></p>
<p>The smooth method used in plotting data points. Supported methods include cubic splines (csplines), Bezier curve (bezier) and other. Please see Gnuplot manual for details.</p>
<p><i>using</i></p>
<p>The &quot;using&quot; keyword of Gnuplot.</p>
<p><i>every</i></p>
<p>The &quot;every&quot; keyword of Gnuplot. Has effect only if the data is input from &quot;datafile&quot;.</p>
<p><i>index</i></p>
<p>The &quot;index&quot; keyword of Gnuplot. Has effect only if the data is input from &quot;datafile&quot;.</p> <h3>Dataset Methods</h3>
<p><i>new</i></p>

<pre>    my $dataset = Chart::Gnuplot::DataSet-&gt;new(%options);
</pre>
<p>Constructor of the dataset object. If no option is specified, default values would be used. See &quot;Dataset Options&quot; for available options.</p>
<p><i>copy</i></p>
<p>Copy the dataset object. This method is especially useful when you want to copy a dataset with highly customized format. E.g.</p>

<pre>    my $dataset = Chart::Gnuplot::DataSet-&gt;new(
        ...
    );
    # $copy and $dataset will have the same format and contain the same data
    my $copy = $dataset-&gt;copy;
</pre>
<p>You may also make multiple copies . E.g.</p>

<pre>    my @copies = $dataset-&gt;copy(10);  # make 10 copies
</pre> <h2>EXAMPLES</h2>
<p>Some simple examples are shown below. Many more come with the distribution.</p>
<dl> 
<dt>1. Plot a mathematical expression</dt> 
<dd> <pre>    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; &quot;expression.png&quot;
    );
    my $dataSet = Chart::Gnuplot::DataSet-&gt;new(
        func =&gt; &quot;sin(x)&quot;
    );
    $chart-&gt;plot2d($dataSet);
    </pre> </dd> 
<dt>2. Plot from two Perl arrays, one for the x-axis data and the other the y-axis.</dt> 
<dd> <pre>    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; &quot;arrays.png&quot;
    );
    my $dataSet = Chart::Gnuplot::DataSet-&gt;new(
        xdata =&gt; \@x,
        ydata =&gt; \@y,
    );
    $chart-&gt;plot2d($dataSet);
    </pre> </dd> 
<dt>3. Plot x-y pairs</dt> 
<dd> <pre>    # Data
    my @xy = (
        [1.1, -3],
        [1.2, -2],
        [3.5,  0],
        ...
    );
    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; &quot;points.png&quot;
    );
    my $dataSet = Chart::Gnuplot::DataSet-&gt;new(
        points =&gt; \@xy
    );
    $chart-&gt;plot2d($dataSet);
    </pre> </dd> 
<dt>4. Plot data from a data file</dt> 
<dd> <pre>    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; &quot;file.png&quot;
    );
    my $dataSet = Chart::Gnuplot::DataSet-&gt;new(
        datafile =&gt; &quot;in.dat&quot;
    );
    $chart-&gt;plot2d($dataSet);
    </pre> </dd> 
<dt>5. Chart title, axis label and legend</dt> 
<dd> <pre>    # Chart object
    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; &quot;trigonometric.gif&quot;,
        title  =&gt; &quot;Three basic trigonometric functions&quot;,
        xlabel =&gt; &quot;angle in radian&quot;,
        ylabel =&gt; &quot;function value&quot;
    );
    # Data set objects
    my $sine = Chart::Gnuplot::DataSet-&gt;new(
        func  =&gt; &quot;sin(x)&quot;,
        title =&gt; &quot;sine function&quot;
    );
    my $cosine = Chart::Gnuplot::DataSet-&gt;new(
        func  =&gt; &quot;cos(x)&quot;,
        title =&gt; &quot;cosine function&quot;
    );
    my $tangent = Chart::Gnuplot::DataSet-&gt;new(
        func  =&gt; &quot;tan(x)&quot;,
        title =&gt; &quot;tangent function&quot;
    );
    $chart-&gt;plot2d($sine, $cosine, $tangent);
    </pre> </dd> 
<dt>6. Title in non-English characters (Thanks to WOLfgang Schricker)</dt> 
<dd> <pre>    use Encode;
    my $title = ...   # Title with German umlauts
    $title = decode(&quot;utf8&quot;, $title);
    Chart::Gnuplot-&gt;new(
        encoding =&gt; 'iso-8859-1',
        title    =&gt; $title,
    );
    </pre> </dd> 
<dt>7. Plot a financial time series</dt> 
<dd> <pre>    my $chart = Chart::Gnuplot-&gt;new(
        output   =&gt; &quot;dj.ps&quot;,
        title    =&gt; &quot;Dow-Jones Index time series&quot;,
        timeaxis =&gt; 'x',
        xtics    =&gt; {
            labelfmt =&gt; '%b%y',
        },
    );
    my $dow = Chart::Gnuplot::DataSet-&gt;new(
        file    =&gt; &quot;dj.dat&quot;,
        timefmt =&gt; '%Y-%m-%d',      # time format of the input data
        style   =&gt; &quot;candlesticks&quot;,
        grid    =&gt; 'on',
    );
    $chart-&gt;plot2d($dow);
    </pre> </dd> 
<dt>8. Plot several graphs on the same image</dt> 
<dd> <pre>    my $chart = Chart::Gnuplot-&gt;new(
        output =&gt; &quot;multiplot.gif&quot;,
    );
    my $left = Chart::Gnuplot-&gt;new();
    my $sine = Chart::Gnuplot::DataSet-&gt;new(
        func  =&gt; &quot;sin(x)&quot;,
    );
    $left-&gt;add2d($sine);
    my $center = Chart::Gnuplot-&gt;new();
    my $cosine = Chart::Gnuplot::DataSet-&gt;new(
        func  =&gt; &quot;cos(x)&quot;,
    );
    $center-&gt;add2d($cosine);
    my $right = Chart::Gnuplot-&gt;new();
    my $tangent = Chart::Gnuplot::DataSet-&gt;new(
        func  =&gt; &quot;tan(x)&quot;,
    );
    $right-&gt;add2d($tangent);
    # Place the Chart::Gnuplot objects in matrix to indicate their locations
    $chart-&gt;multiplot([
        [$left, $center, $right]
    ]);
    </pre> </dd>
</dl> <h2>WISH LIST</h2>
<dl> 
<dt>1. Improve the manual.</dt> 
 
<dt>2. Add curve fitting method.</dt> 
 
<dt>3. Improve the testsuite.</dt> 
 
<dt>4. Reduce number of temporary files generated.</dt> 

</dl> <h2>REQUIREMENTS</h2>
<p>Carp, File::Copy, File::Temp, Storable</p>
<p>Gnuplot &lt;http://www.gnuplot.info&gt;</p>
<p>ImageMagick &lt;http://www.imagemagick.org&gt; (for full feature)</p> <h2>SEE ALSO</h2>
<p>Gnuplot official website &lt;http://www.gnuplot.info&gt;</p> <h2>AUTHOR</h2>
<p>Ka-Wai Mak &lt;kwmak@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2011, 2013-2015 Ka-Wai Mak. All rights reserved.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>

---
title: "Plotchart(3)"
name: "plotchart"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plotchart/"
description: "Plotchart – Simple plotting and charting package"
---

<p>Plotchart – Simple plotting and charting package</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.5?</p><p>package require Tk ?8.5?</p><p>package require Plotchart ?2.6.2?</p><p>::Plotchart::createXYPlot w xaxis yaxis args</p><p>::Plotchart::createStripchart w xaxis yaxis args</p><p>::Plotchart::createTXPlot w timeaxis xaxis args</p><p>::Plotchart::createXLogYPlot w xaxis yaxis args</p><p>::Plotchart::createLogXYPlot w xaxis yaxis args</p><p>::Plotchart::createLogXLogYPlot w xaxis yaxis args</p><p>::Plotchart::createPolarPlot w radius_data args</p><p>::Plotchart::createWindrose w radius_data sectors</p><p>::Plotchart::createIsometricPlot w xaxis yaxis stepsize</p><p>::Plotchart::createHistogram w xaxis yaxis args</p><p>::Plotchart::create3DPlot w xaxis yaxis zaxis args</p><p>::Plotchart::create3DRibbonPlot w yaxis zaxis</p><p>::Plotchart::createPiechart w</p><p>::Plotchart::createSpiralPie w</p><p>::Plotchart::createRadialchart w names scale style</p><p>::Plotchart::createBarchart w xlabels yaxis noseries args</p><p>::Plotchart::createHorizontalBarchart w xaxis ylabel noseries</p><p>::Plotchart::create3DBarchart w yaxis nobars</p><p>::Plotchart::create3DRibbonChart w names yaxis zaxis</p><p>::Plotchart::createBoxplot w xdata ydata orientation</p><p>::Plotchart::createTimechart w time_begin time_end args</p><p>::Plotchart::createGanttchart w time_begin time_end args</p><p>::Plotchart::createRightAxis w_or_plot yaxis</p><p>::Plotchart::createTableChart w columns ?widths?</p><p>::Plotchart::createTernaryDiagram w args</p><p>::Plotchart::createNormalPlot w xscale args</p><p>::Plotchart::createStatusTimeline w xaxis ylabel args</p><p>::Plotchart::createDendrogram w args</p><p>$anyplot title text position</p><p>$anyplot subtitle text</p><p>$anyplot canvas</p><p>$anyplot saveplot filename args</p><p>$anyplot xtext text</p><p>$anyplot ytext text</p><p>$anyplot vtext text</p><p>$anyplot xsubtext text</p><p>$anyplot ysubtext text</p><p>$anyplot vsubtext text</p><p>$anyplot xconfig -option value ...</p><p>$anyplot yconfig -option value ...</p><p>$anyplot background part colour_or_image dir ?brightness?</p><p>$anyplot xticklines colour ?dash?</p><p>$anyplot yticklines colour ?dash?</p><p>$anyplot legend series text ?spacing?</p><p>$anyplot removefromlegend series</p><p>$anyplot legendconfig -option value ...</p><p>$anyplot balloon x y text dir</p><p>$anyplot balloonconfig args</p><p>$anyplot plaintext x y text dir</p><p>$anyplot plaintextconfig args</p><p>$anyplot object itemtype series args</p><p>$anyplot deletedata</p><p>$xyplot plot series xcrd ycrd</p><p>$normalplot plot series mean stdev data</p><p>$normalplot diagonal</p><p>$xyplot plotlist series xlist ylist every</p><p>$xyplot region series xlist ylist</p><p>$xyplot minmax series xcrd ymin ymax</p><p>$histogram plotcumulative series xcrd ycrd</p><p>$xyplot trend series xcrd ycrd</p><p>$xyplot rchart series xcrd ycrd</p><p>$xyplot interval series xcrd ymin ymax ?ycentr?</p><p>$xyplot box-and-whiskers series xcrd ycrd</p><p>$xyplot violin series xcrd ycrd</p><p>$xyplot vector series xcrd ycrd ucmp vcmp</p><p>$xyplot vectorconfig series -option value ...</p><p>$xyplot dot series xcrd ycrd value</p><p>$xyplot dotconfig series -option value ...</p><p>$xyplot contourlines xcrd ycrd values ?classes?</p><p>$xyplot contourlinesfunctionvalues xvec yvec valuesmat ?classes?</p><p>$xyplot contourfill xcrd ycrd values ?classes?</p><p>$xyplot contourbox xcrd ycrd values ?classes?</p><p>$xyplot colorMap colours</p><p>$xyplot legendisolines values classes</p><p>$xyplot legendshades values classes</p><p>$xyplot grid xcrd ycrd</p><p>$xyplot xband ymin ymax</p><p>$xyplot yband xmin xmax</p><p>$xyplot labeldot x y text orient</p><p>$polarplot plot series radius angle</p><p>$windrose plot data colour</p><p>$plot3d plotfunc function</p><p>$plot3d plotfuncont function contours</p><p>$plot3d gridsize nxcells nycells</p><p>$plot3d plotdata data</p><p>$plot3d interpolatedata data contours</p><p>$plot3d colour fill border</p><p>$plot3d ribbon yzpairs</p><p>$plot3d plot yzpairs</p><p>$xyplot dataconfig series -option value ...</p><p>$pie plot data</p><p>$pie colours colour1 colour2 ...</p><p>$pie explode segment</p><p>$radial plot data colour thickness</p><p>$pie colours colour1 colour2 ...</p><p>$barchart plot series ydata colour ?dir? ?brightness?</p><p>$barchart config -option value ...</p><p>$barchart plot series xdata colour ?dir? ?brightness?</p><p>$barchart config -option value ...</p><p>$barchart plot label yvalue colour</p><p>$barchart config -option value ...</p><p>$ribbon line xypairs colour</p><p>$ribbon area xypairs colour</p><p>$boxplot plot series label values</p><p>$boxplot violin series label values</p><p>$timechart period text time_begin time_end colour</p><p>$timechart addperiod time_begin time_end colour</p><p>$timechart milestone text time colour</p><p>$timechart addmilestone time colour</p><p>$timechart vertline text time colour</p><p>$timechart hscroll scrollbar</p><p>$timechart vscroll scrollbar</p><p>$ganttchart task text time_begin time_end completed</p><p>$ganttchart milestone text time colour</p><p>$ganttchart vertline text time</p><p>$ganttchart connect from to</p><p>$ganttchart summary text args</p><p>$ganttchart color keyword newcolor</p><p>$ganttchart font keyword newfont</p><p>$ganttchart hscroll scrollbar</p><p>$ganttchart vscroll scrollbar</p><p>$isoplot plot rectangle x1 y1 x2 y2 colour</p><p>$isoplot plot filled-rectangle x1 y1 x2 y2 colour</p><p>$isoplot plot circle xc yc radius colour</p><p>$isoplot plot filled-circle xc yc radius colour</p><p>$table row items</p><p>$table separator</p><p>$table formatcommand procname</p><p>$table cellconfigure args</p><p>$ternary plot series xcrd ycrd zcrd text dir</p><p>$ternary line series coords</p><p>$ternary fill series coords</p><p>$ternary text xtext ytext ztext</p><p>$ternary ticklines colour</p><p>$timeline plot series item start stop color</p><p>$timeline vertline text time args</p><p>$dendrogram plot series data</p><p>::Plotchart::viewPort w pxmin pymin pxmax pymax</p><p>::Plotchart::worldCoordinates w xmin ymin xmax ymax</p><p>::Plotchart::world3DCoordinates w xmin ymin zmin xmax ymax zmax</p><p>::Plotchart::coordsToPixel w x y</p><p>::Plotchart::coords3DToPixel w x y z</p><p>::Plotchart::polarCoordinates w radmax</p><p>::Plotchart::polarToPixel w rad phi</p><p>::Plotchart::pixelToCoords w x y</p><p>::Plotchart::pixelToIndex w x y</p><p>::Plotchart::determineScale xmin xmax inverted</p><p>::Plotchart::determineScaleFromList values inverted</p><p>::Plotchart::plotconfig charttype component property value</p><p>::Plotchart::plotstyle subcmd style args</p><p>::Plotchart::eraseplot anyplot</p><p>::Plotchart::createTargetDiagram w limits scale</p><p>$target plot series xvalues yvalues</p><p>::Plotchart::createPerformanceProfile w max</p><p>$performance plot series_and_data_pairs</p><p>::Plotchart::createTaylorDiagram w radius_data args</p><p>$taylor plot series stdev corr</p><p>::Plotchart::createHeatmap w rowlabels columnlabels args</p><p>$heatmap plot row label data</p><p>$heatmap plot column label data</p><p>$heatmap plot cell rowlabel columnlabel value</p><p>$heatmap scale values min max</p><p>$heatmap scale colours mincolour maxcolour</p><p>::Plotchart::createCircleplot w labels args</p><p>$circleplot connect label1 label2 colour width</p><p>$circleplot modify label args</p><p>::Plotchart::plotmethod charttype methodname plotproc</p><p>::Plotchart::plotpack w dir args</p><p>$anyplot bindplot event command args</p><p>$anyplot bindlast series event command</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Plotchart is a Tcl-only package that focuses on the easy creation of xy-plots, barcharts and other common types of graphical presentations. The emphasis is on ease of use, rather than flexibility. The procedures that create a plot use the entire canvas window, making the layout of the plot completely automatic.</p>
<p>This results in the creation of an xy-plot in, say, ten lines of code:</p>
 <pre>    package require Plotchart
    canvas .c -background white -width 400 -height 200
    pack   .c -fill both
    #
    # Create the plot with its x- and y-axes
    #
    set s [::Plotchart::createXYPlot .c {0.0 100.0 10.0} {0.0 100.0 20.0}]
    foreach {x y} {0.0 32.0 10.0 50.0 25.0 60.0 78.0 11.0 } {
        $s plot series1 $x $y
    }
    $s title &quot;Data series&quot;
</pre> <p>A drawback of the package might be that it does not do any data management. So if the canvas that holds the plot is to be resized, the whole plot must be redrawn. The advantage, though, is that it offers a number of plot and chart types:</p>
<ul> <li>XY-plots like the one shown above with any number of data series.</li> <li>Stripcharts, a kind of XY-plots where the horizontal axis is adjusted automatically. The result is a kind of sliding window on the data series.</li> <li>Polar plots, where the coordinates are polar instead of cartesian.</li> <li>Histograms, for plotting statistical information.</li> <li>Barcharts, piecharts, Gantt charts, time charts.</li> <li>Isometric plots, where the scale of the coordinates in the two directions is always the same, i.e. a circle in world coordinates appears as a circle on the screen. <p>You can zoom in and out, as well as pan with these plots (<i>Note:</i> this works best if no axes are drawn, the zooming and panning routines do not distinguish the axes), using the mouse buttons with the control key and the arrow keys with the control key.</p> </li> <li>Piecharts, with automatic scaling to indicate the proportions.</li> <li>Barcharts, with either vertical or horizontal bars, stacked bars or bars side by side.</li> <li>Timecharts, where bars indicate a time period and milestones or other important moments in time are represented by triangles.</li> <li>3D plots (both for displaying surfaces and 3D bars)</li>
</ul>
<p>With version 1.5 a new command has been introduced: plotconfig, which can be used to configure the plot options for particular types of plots and charts (cf. <b>CONFIGURATION OPTIONS AND OTHER COMMANDS</b>) With version 1.8.3 several new features were introduced, which allow more interactivity (cf. <b>INTERACTIVE USE</b>) With version 2.0 it has become possible to put several plots or charts in one canvas.</p> <h2>PLOT CREATION COMMANDS</h2>
<p>You create the plot or chart with one single command and then fill the plot with data:</p>
<dl> 
<dt><b>::Plotchart::createXYPlot</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>args</i></dt> 
<dd>Create a new xy-plot (configuration type: xyplot).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis, in this order. For an inverted axis, where the maximum appears on the left-hand side, use: maximum, minimum and a <i>negative</i> stepsize.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order. For an inverted axis, where the maximum appears at the bottom, use: maximum, minimum and a <i>negative</i> stepsize.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options that influence the appearance of the plot:</dd>
</dl> <ul> <li><i>-xlabels {labels}:</i> Custom labels for the x-axis. If the labels are numeric, they are positioned according to the given scale, otherwise they are positioned with equal distance, based on the number of labels. Note: this only works if the stepsize of the xaxis argument is the empty string.</li> <li><i>-ylabels {labels}:</i> Similarly, custom labels for the y-axis.</li> <li><i>-box {measures}:</i> See <b>ARRANGING MULTIPLE PLOTS IN A CANVAS</b></li> <li><i>-axesbox {measures}:</i> See <b>ARRANGING MULTIPLE PLOTS IN A CANVAS</b></li> <li><i>-timeformat format:</i> See <b>USING DATE/TIME LABELS</b></li> <li><i>-gmt 0/1:</i> See <b>USING DATE/TIME LABELS</b></li> <li><i>-axestozero:</i> Draw the axes at the origin (1), or at the sides of the plot area (0, default). This option is implemented for XY plots only.</li> <li><i>-isometric:</i> Rescale the axes, so that a square in the coordinates appears as a square on the screen (1), or use the given extremes (0, default). This option is implemented for XY plots only.</li>
</ul> 
<dl> 
<dt><b>::Plotchart::createStripchart</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>args</i></dt> 
<dd>Create a new strip chart (configuration type: stripchart). The only difference to a regular XY plot is that the x-axis will be automatically adjusted when the x-coordinate of a new point exceeds the maximum.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis, in this order. Note that an inverted x-axis is <i>not</i> supported for this type of plot.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order. For an inverted axis, where the maximum appears at the bottom, use: maximum, minimum and a <i>negative</i> stepsize.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options - see the XY-plot for more information.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createTXPlot</b> <i>w</i> <i>timeaxis</i> <i>xaxis</i> <i>args</i></dt> 
<dd>Create a new time-x-plot (configuration type: txplot). The horizontal axis represents the date/time of the data and the vertical axis the values themselves.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>timeaxis</i> (in)</dt> 
<dd>A 3-element list containing the minimum and maximum date/time to be shown and the stepsize (<i>in days</i>) for the time-axis, in this order. Note that an inverted time-axis is <i>not</i> supported.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the vertical axis, in this order. For an inverted axis, where the maximum appears at the bottom, use: maximum, minimum and a <i>negative</i> stepsize.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options - see the XY-plot for more information.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createXLogYPlot</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>args</i></dt> 
<dd>Create a new xy-plot where the y-axis has a logarithmic scale (configuration type: xlogyplot). <p>The data should be given as for a linear scale, as the logarithmic transformation is taken of internally.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis, in this order. For an inverted axis, where the maximum appears on the left-hand side, use: maximum, minimum and a <i>negative</i> stepsize.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 2-element list containing minimum and maximum for the y-axis, in this order. Note that an inverted logarithmic axis is <i>not</i> supported.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options - see the XY-plot for more information.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createLogXYPlot</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>args</i></dt> 
<dd>Create a new xy-plot where the x-axis has a logarithmic scale (configuration type: logxyplot). <p>The data should be given as for a linear scale, as the logarithmic transformation is taken of internally.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 2-element list containing minimum and maximum for the x-axis, in this order. Note that an inverted logarithmic axis is <i>not</i> supported.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order. For an inverted axis, where the maximum appears on the left-hand side, use: maximum, minimum and a <i>negative</i> stepsize.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options - see the XY-plot for more information.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createLogXLogYPlot</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>args</i></dt> 
<dd>Create a new xy-plot where both the x-axis and the y-axis have a logarithmic scale (configuration type: logxlogyplot). <p>The data should be given as for a linear scale, as the logarithmic transformation is taken of internally.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 2-element list containing minimum and maximum for the x-axis, in this order. Note that an inverted logarithmic axis is <i>not</i> supported.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 2-element list containing minimum and maximum for the y-axis, in this order. Note that an inverted logarithmic axis is <i>not</i> supported.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options - see the XY-plot for more information.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createPolarPlot</b> <i>w</i> <i>radius_data</i> <i>args</i></dt> 
<dd>Create a new polar plot (configuration type: polarplot).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>radius_data</i> (in)</dt> 
<dd>A 2-element list containing maximum radius and stepsize for the radial axis, in this order.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options - see the XY-plot for more information.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createWindrose</b> <i>w</i> <i>radius_data</i> <i>sectors</i></dt> 
<dd>Create a new windrose diagram. The diagram will consist of concentric circles as defined by the <i>radius_data</i> argument and a number of sectors (given by the <i>sectors</i> argument). The sectors are drawn in the &quot;nautical&quot; convention, that is: the first is located at the positive y-axis, the second is to the right and so on in a clockwise direction.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the diagram</dd> 
<dt>list <i>radius_data</i> (in)</dt> 
<dd>A 2-element list, the first element is the maximum radius, the second is the step to be used for the circles.</dd> 
<dt>int <i>sectors</i></dt> 
<dd>Number of sectors to use (defaults to 16).</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createIsometricPlot</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>stepsize</i></dt> 
<dd>Create a new isometric plot, where the vertical and the horizontal coordinates are scaled so that a circle will truly appear as a circle (configuration type: isometric).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 2-element list containing minimum, and maximum for the x-axis, in this order.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 2-element list containing minimum, and maximum for the y-axis, in this order.</dd> 
<dt>float|<b>noaxes</b> <i>stepsize</i> (in)</dt> 
<dd>Either the stepsize used by both axes or the keyword <b>noaxes</b> to signal the plot that it should use the full area of the widget, to not draw any of the axes.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createHistogram</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>args</i></dt> 
<dd>Create a new histogram (configuration type: histogram).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis, in this order.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more options - see the XY-plot for more information.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::create3DPlot</b> <i>w</i> <i>xaxis</i> <i>yaxis</i> <i>zaxis</i> <i>args</i></dt> 
<dd>Create a new 3D plot.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis, in this order.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order.</dd> 
<dt>list <i>zaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the z-axis, in this order.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Optional list of options (keyword-value pairs). Currently supported: -xlabels to set the labels for the x-axis.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::create3DRibbonPlot</b> <i>w</i> <i>yaxis</i> <i>zaxis</i></dt> 
<dd>Create a new 3D ribbon plot. It is a simplification of the full 3D plot and allows for the drawing of a ribbon only (the x-axis is dropped).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order.</dd> 
<dt>list <i>zaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the z-axis, in this order.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createPiechart</b> <i>w</i></dt> 
<dd>Create a new piechart (configuration type: piechart).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createSpiralPie</b> <i>w</i></dt> 
<dd>Create a new &quot;spiral pie&quot; (configuration type: spiralpie), a variation on the ordinary piechart. The value is used to scale the radius, rather than the angle. By default the data are sorted.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createRadialchart</b> <i>w</i> <i>names</i> <i>scale</i> <i>style</i></dt> 
<dd>Create a new radial chart (the data are drawn as a line connecting the spokes of the diagram) (configuration type: radialchart).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>names</i> (in)</dt> 
<dd>Names for the spokes.</dd> 
<dt>float <i>scale</i> (in)</dt> 
<dd>Scale value to determine the position of the data along the spokes.</dd> 
<dt>string <i>style</i> (in)</dt> 
<dd>Style of the chart (optional). One of:</dd>
</dl> <ul> <li><i>lines</i> - the default: draw the data as independent polylines.</li> <li><i>cumulative</i> - draw the data as polylines where the data are accumulated.</li> <li><i>filled</i> - draw the data as filled polygons where the data are accumulated</li>
</ul> 
<dl> 
<dt><b>::Plotchart::createBarchart</b> <i>w</i> <i>xlabels</i> <i>yaxis</i> <i>noseries</i> <i>args</i></dt> 
<dd>Create a new barchart with vertical bars (configuration type: vertbars). The horizontal axis will display the labels contained in the argument <i>xlabels</i>. The number of series given by <i>noseries</i> determines both the width of the bars, and the way the series will be drawn. <p>If the keyword <b>stacked</b> was specified the series will be drawn stacked on top of each other. Otherwise each series that is drawn will be drawn shifted to the right.</p> <p>The number of series determines the width of the bars, so that there is space of that number of bars. If you use a floating-point number, like 2.2, instead of an integer, like 2, a small gap between the sets of bars will be drawn - the width depends on the fractional part.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xlabels</i> (in)</dt> 
<dd>List of labels for the x-axis. Its length also determines the number of bars that will be plotted per series.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order.</dd> 
<dt>int|<b>stacked</b> <i>noseries</i> (in)</dt> 
<dd>The number of data series that will be plotted. This has to be an integer number greater than zero (if <b>stacked</b> is not used).</dd> 
<dt>string <i>args</i> (in)</dt> 
<dd>One or more key-value pairs defining the options. Specific to barcharts: <b>-xlabelangle</b> value, the angle under which the labels should be drawn. This defaults to 0 - horizontal text. This option is especially useful if you have fairly long labels.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createHorizontalBarchart</b> <i>w</i> <i>xaxis</i> <i>ylabel</i> <i>noseries</i></dt> 
<dd>Create a new barchart with horizontal bars (configuration type: horizbars). The vertical axis will display the labels contained in the argument <i>ylabels</i>. The number of series given by <i>noseries</i> determines both the width of the bars, and the way the series will be drawn. <p>If the keyword <b>stacked</b> was specified the series will be drawn stacked from left to right. Otherwise each series that is drawn will be drawn shifted upward.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis, in this order.</dd> 
<dt>list <i>ylabels</i> (in)</dt> 
<dd>List of labels for the y-axis. Its length also determines the number of bars that will be plotted per series.</dd> 
<dt>int|<b>stacked</b> <i>noseries</i> (in)</dt> 
<dd>The number of data series that will be plotted. This has to be an integer number greater than zero (if <b>stacked</b> is not used).</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::create3DBarchart</b> <i>w</i> <i>yaxis</i> <i>nobars</i></dt> 
<dd>Create a new barchart with 3D vertical bars (configuration type: 3dbars). The horizontal axis will display the labels per bar. The number of bars given by <i>nobars</i> determines the position and the width of the bars. The colours can be varied per bar. (This type of chart was inspired by the Wiki page on 3D bars by Richard Suchenwirth.)</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order.</dd> 
<dt>int <i>nobars</i> (in)</dt> 
<dd>The number of bars that will be plotted.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::create3DRibbonChart</b> <i>w</i> <i>names</i> <i>yaxis</i> <i>zaxis</i></dt> 
<dd>Create a new &quot;ribbon chart&quot; (configuration type: 3dribbon). This is a chart where the data series are represented as ribbons in a three-dimensional axis system. Along the x-axis (which is &quot;into&quot; the screen) the names are plotted, each representing a single series. The first plot command draws the furthest series, the second draws the series in front of that and so on.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Names of the series, plotted as labels along the x-axis</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis (drawn horizontally!), in this order.</dd> 
<dt>list <i>zaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the z-axis (drawn vertically), in this order.</dd> 
<dt>int <i>nobars</i> (in)</dt> 
<dd>The number of bars that will be plotted.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createBoxplot</b> <i>w</i> <i>xdata</i> <i>ydata</i> <i>orientation</i></dt> 
<dd>Create a new boxplot with horizontal or vertical boxes (box-and-whiskers) (configuration type: boxplot). Depending on the orientation the x- or y-axis is drawn with labels. The boxes are drawn based on the raw data (see the plot subcommand for this type of plot).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>xdata</i> (in)</dt> 
<dd>This is either a 3-element list containing minimum, maximum and stepsize for the x-axis, in this order (when orientation is horizontal), or a list of labels for the x-axis (when orientation is vertical). The length of the label list also determines the number of boxes that can be plotted. The labels are also used in the plot subcommand.</dd> 
<dt>list <i>ydata</i> (in)</dt> 
<dd>This is either a 3-element list containing minimum, maximum and stepsize for the y-axis, in this order (when orientation is vertical), or a list of labels for the y-axis (when orientation is horizontal). The length of the label list also determines the number of boxes that can be plotted. The labels are also used in the plot subcommand.</dd> 
<dt>string <i>orientation</i> (in)</dt> 
<dd>If given, &quot;horizontal&quot; or &quot;vertical&quot; determines the orientation of the boxes. This optional value (default: horizontal) also determines the interpretation of the xdata and ydata arguments.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createTimechart</b> <i>w</i> <i>time_begin</i> <i>time_end</i> <i>args</i></dt> 
<dd>Create a new timechart (configuration type: timechart). The time axis (= x-axis) goes from <i>time_begin</i> to <i>time_end</i>, and the vertical spacing is determined by the number of items to plot.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>string <i>time_begin</i> (in)</dt> 
<dd>The start time given in a form that is recognised by the <b>clock scan</b> command (e.g. &quot;1 january 2004&quot;).</dd> 
<dt>string <i>time_end</i> (in)</dt> 
<dd>The end time given in a form that is recognised by the <b>clock scan</b> command (e.g. &quot;1 january 2004&quot;).</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>The remaining arguments can be:</dd>
</dl> <ul> <li>The expected/maximum number of items. This determines the vertical spacing. (If given, it must be the first argument after &quot;time_end&quot;</li> <li>The keyword -barheight and the number of pixels per bar. This is an alternative method to determine the vertical spacing.</li> <li>The keyword -ylabelwidth and the number of pixels to reserve for the labels at the y-axis.</li>
</ul> <dl> 
<dt><b>::Plotchart::createGanttchart</b> <i>w</i> <i>time_begin</i> <i>time_end</i> <i>args</i></dt> 
<dd>Create a new Gantt chart (configuration type: ganttchart). The time axis (= x-axis) goes from <i>time_begin</i> to <i>time_end</i>, and the vertical spacing is determined by the number of items to plot. Via the specific commands you can then add tasks and connections between the tasks.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>string <i>time_begin</i> (in)</dt> 
<dd>The start time given in a form that is recognised by the <b>clock scan</b> command (e.g. &quot;1 january 2004&quot;).</dd> 
<dt>string <i>time_end</i> (in)</dt> 
<dd>The end time given in a form that is recognised by the <b>clock scan</b> command (e.g. &quot;1 january 2004&quot;).</dd> 
<dt>arguments <i>args</i> (in)</dt> 
<dd>The remaining arguments can be:</dd>
</dl> <ul> <li>The expected/maximum number of items. This determines the vertical spacing. (If given this way, it must be the first argument after &quot;time_end&quot;)</li> <li>The expected/maximum width of the descriptive text (roughly in characters, for the actual space reserved for the text, it is assumed that a character is about ten pixels wide). Defaults to 20. (If given this way, it must be the second argument after &quot;time_end&quot;).</li> <li>The keyword -barheight and the number of pixels per bar. This is an alternative method to determine the vertical spacing.</li> <li>The keyword -ylabelwidth and the number of pixels to reserve for the labels at the y-axis.</li>
</ul> <dl> 
<dt><b>::Plotchart::createRightAxis</b> <i>w_or_plot</i> <i>yaxis</i></dt> 
<dd>Create a plot command that will use a right axis instead of the left axis (configuration type: inherited from the existing plot). The canvas widget must already contain an ordinary plot, as the horizontal axis and other properties are reused. Preferably use the plot command, as with multiple plots in a canvas (also when redefining an existing plot!), the wrong geometry might be used. <p>To plot data using the right axis, use this new command, to plot data using the <i>left</i> axis, use the original plot command.</p> </dd>
</dl> <dl> 
<dt>widget <i>w_or_plot</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot or preferably the plot command for the plot with the left axis.</dd> 
<dt>list <i>yaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the y-axis, in this order.</dd>
</dl> <dl> 
<dt><b>::Plotchart::createTableChart</b> <i>w</i> <i>columns</i> ?widths?</dt> 
<dd>Create a command to draw a table. You can use a variety of commands to draw the actual rows of the table, but the number of columns is fixed. (See <b>TABLE CHARTS</b> for an example)</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas widget to hold the table.</dd> 
<dt>list <i>columns</i> (in)</dt> 
<dd>The headers of the columns in the table. The number of elements determines the number of columns.</dd> 
<dt>list <i>widths</i> (in)</dt> 
<dd>If given, either a single value, the width in pixels for all columns or for each column the width of that column. If not given, the table is spread out over the width of the canvas (minus the margins).</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createTernaryDiagram</b> <i>w</i> <i>args</i></dt> 
<dd>Create a command to draw a ternary diagram (configuration type: ternary). You can draw individual (labelled) data points in the diagram, lines and filled polygons.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas widget to hold the ternary diagram.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more option-value pairs to influence the position and the appearance of the diagram. In addition to the positioning options (-box and -axesbox) the diagram supports: <i>-fractions yes/no</i>, to display numbers 0 to 1 instead of 0 to 100% and <i>-steps number</i> to influence the number of labels along the three sides.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createNormalPlot</b> <i>w</i> <i>xscale</i> <i>args</i></dt> 
<dd>Create a command to draw a normal plot - useful to investigate whether a data set is normally distributed or not. In that case the data will fall on or near the diagonal. As such, it is a specialised plotting procedure. <p>The details of the plotting procedure have been adopted from the <i>qqnorm</i> in the &quot;R&quot; <i>stats</i> package and described on Wikipedia.</p> <p>As the implementation of this plot type relies on the <i>math::statistics</i> package, it is only available if that package can be loaded.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas widget to hold the normal plot.</dd> 
<dt>list <i>xscale</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis in this order. The scaling of the y-axis is determined from that. <i>Important:</i> the scale is to be given in terms of the normalised data, that is: 0 represents the mean of the data, 1 one standard deviation away from the mean etc.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more option-value pairs to influence the position and the appearance of the plot - see the XY-plot for more details.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::createStatusTimeline</b> <i>w</i> <i>xaxis</i> <i>ylabel</i> <i>args</i></dt> 
<dd>Create a command to draw a so-called status timeline. Its layout is similar to a horizontal barchart, but the bars are drawn in different colours, each representing the status of the item as it varies over time (the horizontal axis).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas widget to hold the ternary diagram.</dd> 
<dt>list <i>xaxis</i> (in)</dt> 
<dd>A 3-element list containing minimum, maximum and stepsize for the x-axis, in this order.</dd> 
<dt>list <i>ylabels</i> (in)</dt> 
<dd>List of labels for the y-axis. Its length also determines the number of bars that will be plotted per series.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more option-value pairs to influence the position and the appearance of the diagram. In addition to the positioning options (-box and -axesbox) the diagram supports: <i>-xaxis yes/no</i>, to turn displaying the numeric labels on or off.</dd>
</dl> <dl> 
<dt><b>::Plotchart::createDendrogram</b> <i>w</i> <i>args</i></dt> 
<dd>Create a dendrogram to plot hierarchically organised data. The labels that identify the endpoints of the hierarchy can all be drawn on the same level or where their branch ends. This is controlled by the option &quot;-extend&quot;. <p>The data are organised as nested lists, like:</p> </dd>
</dl> <pre>     \$dendrogram plot data { {&quot;Label1&quot;  &quot;Label2&quot;} {F {A B} {C {D E}}} }
</pre> <dl> 
 
<dd>Sublists with more than one element are considered a branching and are drawn in that way. Sublists with only one element are considered a leaf and are drawn as text. Because a string with two or more words can not be distinguished from a list with two or more elements, a provision is made for this situation: if the first element is &quot;LEAF&quot;, then the list is considered to consist of leafs only and all elements (even if they are actually nested lists themselves are drawn as text:</dd>
</dl> <pre>     \$dendrogram plot data { {LEAF &quot;Label 1&quot;  &quot;Label 2&quot;} {F {A B} {C {D E}}} }
</pre> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas widget to hold the dendrogram.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more option-value pairs:</dd>
</dl> <ul> <li>The option &quot;-direction&quot; takes one of the following values: left-right, right-left, top-bottom, bottom-top, with &quot;top-bottom&quot; as the default. The tree will be drawn according to this option, the labels appear either horizontally or vertically at the end of the tree.</li> <li>The option &quot;-extend&quot; with value 1 (default) or 0 (no extension) to indicate that the labels should all appear at the same level.</li>
</ul>  <h2>PLOT METHODS</h2>
<p>Each of the creation commands explained in the last section returns the name of a new object command that can be used to manipulate the plot or chart. The subcommands available to a chart command depend on the type of the chart.</p>
<p>General subcommands for all types of charts. \$anyplot is the command returned by the creation command:</p>
<dl> 
<dt><b>$anyplot</b> title <i>text</i> <i>position</i></dt> 
<dd>Specify the title of the whole chart.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text of the title to be drawn.</dd> 
<dt>string <i>position</i> (in)</dt> 
<dd>The position of the title. The default position is &quot;center&quot;, but you can alternatively use &quot;left&quot; or &quot;right&quot;. You can use multiple titles with different positions.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> subtitle <i>text</i></dt> 
<dd>Specify the subtitle of the whole chart.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text of the subtitle to be drawn.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> canvas</dt> 
<dd>Return the name of the canvas (or the alias if you use more than one plot within a canvas). Use this value for the coordinate transformations.  </dd> 
<dt><b>$anyplot</b> saveplot <i>filename</i> <i>args</i></dt> 
<dd>Draws the plot into a file, using PostScript.</dd>
</dl> <dl> 
<dt>string <i>filename</i> (in)</dt> 
<dd>Contain the path name of the file to write the plot to.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>If the standard PostScript output is used, the option -plotregion can be specifed to save the whole plot (value: bbox) regardless of what is visible in the window. The default (value: window) is to only plot the visible part of the plot. <p>Optionally you can specify the option -format &quot;some picture format&quot; to store the plot in a different file than a PostScript file. This, however, relies on the Img package to do the actual job.</p> <p><i>Note:</i> Because the window holding the plot must be fully visible before Img can successfully grab it, it is raised first. On some systems, for instance Linux with KDE, raising a window is not done automatically, but instead you need to click on the window in the task bar. Similar things happen on Windows XP.</p> <p>There seems to be something wrong under some circumstances, so instead of waiting for the visibility of the window, the procedure simply waits two seconds. It is not ideal, but it seems to work better.</p> </dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> xtext <i>text</i></dt> 
<dd>Specify the title of the (horizontal) x-axis, for those plots that have a straight x-axis.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text of the x-axis label to be drawn.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> ytext <i>text</i></dt> 
<dd>Specify the title of the (horizontal) y-axis, for those plots that have a straight y-axis.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text of the y-axis label to be drawn.</dd>
</dl> <dl> 
<dt><b>$anyplot</b> vtext <i>text</i></dt> 
<dd>Draw a <i>vertical</i> label to the y-axis. Note: this requires Tk 8.6 or later, for older versions it does nothing.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>Text to drawn to the y-axis</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> xsubtext <i>text</i></dt> 
<dd>Specify the subtext of the (horizontal) x-axis, for those plots that have a straight x-axis. This text is drawn below the primary text. <p>Since this involves positioning the primary text and setting margins, you need to set the option &quot;usesubtext&quot; for the bottom axis via the plotstyle command. The relevant options are: usesubtext, subtextcolor and subtextfont.</p> </dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The secondary text of the x-axis label to be drawn.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> ysubtext <i>text</i></dt> 
<dd>Specify the subtext of the (vertical) y-axis, for those plots that have a straight y-axis. This text is drawn below the primary text, for both axes on the left and the right. <p>Since this involves positioning the primary text and setting margins, you need to set the option &quot;usesubtext&quot; for the left or right axis via the plotstyle command. The relevant options are: usesubtext, subtextcolor and subtextfont.</p> </dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The secondary text of the y-axis label to be drawn.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> vsubtext <i>text</i></dt> 
<dd>Specify the subtext of the (vertical) y-axis, for those plots that have a straight y-axis. This text is drawn to the <i>right</i> of the primary text, for both axes on the left and the right. <p>Since this involves positioning the primary text and setting margins, you need to set the option &quot;usesubtext&quot; for the left or right axis via the plotstyle command. The relevant options are: usevsubtext, vsubtextcolor and vsubtextfont. (Note the &quot;v&quot; to distinguish this option from the text at the top of a vertical axis that is drawn via <i>$anyplot ytext</i> or <i>$anyplot ysubtext</i>.)</p> </dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The secondary (vertical) text of the y-axis label to be drawn.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> xconfig <b>-option</b> <i>value</i> ...</dt> 
<dd>Set one or more configuration parameters for the x-axis. The following options are supported:</dd>
</dl> <dl> 
<dt><b>format</b> fmt</dt> 
<dd>The format for the numbers along the axis.</dd> 
<dt><b>ticklength</b> length</dt> 
<dd>The length of the tickmarks (in pixels).</dd> 
<dt><b>ticklines</b> boolean</dt> 
<dd>Whether to draw ticklines (<b>true</b>) or not (<b>false</b>).</dd> 
<dt><b>scale</b> scale_data</dt> 
<dd>New scale data for the axis, i.e. a 3-element list containing minimum, maximum and stepsize for the axis, in this order. <p><i>Beware:</i> Setting this option will clear all data from the plot.</p> </dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> yconfig <b>-option</b> <i>value</i> ...</dt> 
<dd>Set one or more configuration parameters for the y-axis. This method accepts the same options and values as the method <b>xconfig</b>.</dd> 
<dt><b>$anyplot</b> background <i>part</i> <i>colour_or_image</i> <i>dir</i> ?brightness?</dt> 
<dd>Set the background of a part of the plot</dd>
</dl> <dl> 
<dt>string <i>part</i></dt> 
<dd>Which part of the plot: &quot;axes&quot; for the axes area and &quot;plot&quot; for the inner part. The interpretation depends on the type of plot. Two further possibilities are:</dd>
</dl> <ul> <li><i>image</i>, in which case a predefined image is loaded into the background of the plot.</li> <li><i>gradient</i>, in which case the background is coloured in different shades of the given colour. The &quot;dir&quot; argument specifies the direction in which the colour gets whiter.</li>
</ul> <dl> 
<dt>string <i>colour_or_image</i></dt> 
<dd>Colour for that part or the name of the image if &quot;part&quot; is &quot;image&quot;</dd> 
<dt>string <i>dir</i></dt> 
<dd>The direction of the gradient. One of: top-down, bottom-up, left-right or right-left.</dd> 
<dt>string <i>brightness</i></dt> 
<dd>Indicates whether the colour should become brighter (bright) or darker (dark). Defaults to bright</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> xticklines <i>colour</i> ?dash?</dt> 
<dd>Draw vertical ticklines at each tick location</dd>
</dl> <dl> 
<dt>string <i>colour</i></dt> 
<dd>Colour of the lines. Specifying an empty colour (&quot;&quot;) removes them again. Defaults to &quot;black&quot;</dd> 
<dt>string <i>dash</i></dt> 
<dd>Optional argument to specify the dash pattern for the lines. Defaults to &quot;lines&quot; Possible values: lines, dots1, dots2, dots3, dots4, dots5. The actual effect depends on the platform.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> yticklines <i>colour</i> ?dash?</dt> 
<dd>Draw horizontal ticklines at each tick location</dd>
</dl> <dl> 
<dt>string <i>colour</i></dt> 
<dd>Colour of the lines. Specifying an empty colour (&quot;&quot;) removes them again Defaults to &quot;black&quot;</dd> 
<dt>string <i>dash</i></dt> 
<dd>Optional argument to specify the dash pattern for the lines. Defaults to &quot;lines&quot; Possible values: lines, dots1, dots2, dots3, dots4, dots5. The actual effect depends on the platform.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> legend <i>series</i> <i>text</i> ?spacing?</dt> 
<dd>Add an entry to the legend. The series determines which graphical symbol is to be used. (As a side effect the legend is actually drawn.)</dd>
</dl> <dl> 
<dt>string <i>series</i></dt> 
<dd>Name of the data series. This determines the colour of the line and the symbol (if any) that will be drawn.</dd> 
<dt>string <i>text</i></dt> 
<dd>Text to be drawn next to the line/symbol.</dd> 
<dt>integer <i>spacing</i></dt> 
<dd>Optional argument to specify the vertical spacing between the entries (in pixels). (Note that this spacing will be reused later.)</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> removefromlegend <i>series</i></dt> 
<dd>Remove an entry for a series from the legend and redraw it.</dd>
</dl> <dl> 
<dt>string <i>series</i></dt> 
<dd>Name of the data series to be removed.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> legendconfig <b>-option</b> <i>value</i> ...</dt> 
<dd>Set one or more options for the legend. The legend is drawn as a rectangle with text and graphics inside.</dd>
</dl> <dl> 
<dt><b>background</b> colour</dt> 
<dd>Set the colour of the background (the default colour is white). Set to the empty string for a transparant legend.</dd> 
<dt><b>border</b> colour</dt> 
<dd>Set the colour of the border (the default colour is black). Set to the empty string if you do not want a border.</dd> 
<dt><b>canvas</b> c</dt> 
<dd>Draw the legend in a different canvas widget. This gives you the freedom to position the legend outside the actual plot.</dd> 
<dt><b>font</b> font</dt> 
<dd>Set the font used to draw the text next to the symbol.</dd> 
<dt><b>legendtype</b> type</dt> 
<dd>Override the type of the legend, that is pre-defined for the current type of plot. May be one of: rectangle or line.</dd> 
<dt><b>position</b> corner</dt> 
<dd>Set the position of the legend. May be one of: top-left, top-right, bottom-left or bottom-right. (Default value is top-right.)</dd> 
<dt><b>spacing</b> pixels</dt> 
<dd>Set the vertical spacing between entries in the legend (in pixels). bottom-left or bottom-right. (Default value is 10 pixels.)</dd> 
<dt><b>order</b> string</dt> 
<dd>Determine the ordering of the legend entries - &quot;normal&quot; means the order in which the entries are defined, &quot;reverse&quot; exactly the opposite. (Default: normal)</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> balloon <i>x</i> <i>y</i> <i>text</i> <i>dir</i></dt> 
<dd>Add balloon text to the plot (except for 3D plots). The arrow will point to the given x- and y-coordinates. For xy-graphs and such, the coordinates are directly related to the axes; for vertical barcharts the x-coordinate is measured as the number of bars minus 1 and similar for horizontal barcharts.</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>X-coordinate of the point that the arrow of the balloon will point to.</dd> 
<dt>float <i>y</i></dt> 
<dd>Y-coordinate of the point that the arrow of the balloon will point to.</dd> 
<dt>string <i>text</i></dt> 
<dd>Text to be drawn in the balloon.</dd> 
<dt>string <i>dir</i></dt> 
<dd>Direction of the arrow, one of: north, north-east, east, south-east, south, south-west, west or north-west.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> balloonconfig <i>args</i></dt> 
<dd>Configure the balloon text for the plot. The new settings will be used for the next balloon text.</dd>
</dl> <dl> 
<dt><b>font</b> fontname</dt> 
<dd>Font to be used for the text</dd> 
<dt><b>justify</b> left|center|right</dt> 
<dd>Way to justify multiline text</dd> 
<dt><b>textcolour</b> colour</dt> 
<dd>Colour for the text (synonym: textcolor)</dd> 
<dt><b>background</b> colour</dt> 
<dd>Background colour for the balloon</dd> 
<dt><b>outline</b> colour</dt> 
<dd>Colour of the outline of the balloon</dd> 
<dt><b>margin</b> value</dt> 
<dd>Margin around the text (in pixels)</dd> 
<dt><b>rimwidth</b> value</dt> 
<dd>Width of the outline of the balloon (in pixels)</dd> 
<dt><b>arrowsize</b> value</dt> 
<dd>Length factor for the arrow (in pixels)</dd>
</dl> <dl> 
<dt><b>$anyplot</b> plaintext <i>x</i> <i>y</i> <i>text</i> <i>dir</i></dt> 
<dd>Add plain text to the plot (except for 3D plots). The text is positioned at the given x- and y-coordinates. For xy-graphs and such, the coordinates are directly related to the axes; for vertical barcharts the x-coordinate is measured as the number of bars minus 1 and similar for horizontal barcharts.</dd>
</dl> <dl> 
<dt>float <i>x</i></dt> 
<dd>X-coordinate of the text position</dd> 
<dt>float <i>y</i></dt> 
<dd>Y-coordinate of the text position</dd> 
<dt>string <i>text</i></dt> 
<dd>Text to be drawn.</dd> 
<dt>string <i>dir</i></dt> 
<dd>Anchor for the text, one of: north, north-east, east, south-east, south, south-west, west or north-west.</dd>
</dl> 
<dl> 
<dt><b>$anyplot</b> plaintextconfig <i>args</i></dt> 
<dd>Configure the plain text annotation for the plot. The new settings will be used for the next plain text.</dd>
</dl> <dl> 
<dt><b>font</b> fontname</dt> 
<dd>Font to be used for the text</dd> 
<dt><b>justify</b> left|center|right</dt> 
<dd>Way to justify multiline text</dd> 
<dt><b>textcolour</b> colour</dt> 
<dd>Colour for the text (synonym: textcolor)</dd>
</dl> <dl> 
<dt><b>$anyplot</b> object <i>itemtype</i> <i>series</i> <i>args</i></dt> 
<dd>Draw a canvas item in the plot where the coordinates are scaled using the coordinate system of the plot. In addition to the standard canvas types, it also supports circles, dots and crosses. <p><i>Note:</i> Currently implemented for xy-plots, (vertical and horizontal) barcharts, and piecharts.</p> <p><i>Note:</i> To add an entry in the legend for the object, you can use the <i>dataconfig</i> subcommand with a type &quot;rectangle&quot;. This will cause a rectangle to be shown.</p> </dd>
</dl> <dl> 
<dt>string <i>itemtype</i> (in)</dt> 
<dd>Name of a standard canvas item or &quot;circle&quot;, &quot;dot&quot; or &quot;cross&quot;</dd> 
<dt>string <i>series</i> (in)</dt> 
<dd>The data series it belongs to, used for setting the default drawing options</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>List of coordinates and drawing options</dd>
</dl> <dl> 
<dt><b>$anyplot</b> deletedata</dt> 
<dd>Remove the lines, symbols and other graphical object associated with the actual data from the plot. <p><i>Note:</i> Currently implemented for xy-plots only</p> <p><i>Note:</i> The existing options for data series and the legend entry are kept as they were.</p> <p><i>Note:</i> Currently there are side effects if the canvas contains more than one plot.</p> </dd>
</dl>
<p><i>Note:</i> The commands <b>xconfig</b> and <b>yconfig</b> are currently implemented only for XY-plots and only the option <b>-format</b> has any effect.</p>
<p>For <i>xy plots</i>, <i>stripcharts</i>, <i>histograms</i> and <i>time-x-plots</i>:</p>
<dl> 
<dt><b>$xyplot</b> plot <i>series</i> <i>xcrd</i> <i>ycrd</i></dt> 
<dd>Add a data point to the plot.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the new point belongs to.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the new point. (For time-x plots this must be valid date/time that can be read with the <i>clock scan</i> command).</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>Y-coordinate of the new point.</dd>
</dl> <p>For <i>normal plots</i>:</p>
<dl> 
<dt><b>$normalplot</b> plot <i>series</i> <i>mean</i> <i>stdev</i> <i>data</i></dt> 
<dd>Plot the data set using the given mean and stanard deviation. <p>As you give the mean and standard deviation separately, the plot can be used for several data series or for adding to an existing data series.</p> </dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series - used to determine the appearance</dd> 
<dt>float <i>mean</i> (in)</dt> 
<dd>Assumed mean of the data set.</dd> 
<dt>float <i>stdev</i> (in)</dt> 
<dd>Assumed standard deviation of the data set.</dd> 
<dt>list <i>data</i> (in)</dt> 
<dd>List of the data comprising the data set</dd>
</dl> <dl> 
<dt><b>$normalplot</b> diagonal</dt> 
<dd>Draw a diagonal line, indicating the ideal normally distributed data set.</dd>
</dl>
<p>For <i>xy, x-log y, log-x-y, log-x-log-y plots</i> there is the additional command <i>plotlist</i>, which is useful for plotting a large amount of data:</p>
<dl> 
<dt><b>$xyplot</b> plotlist <i>series</i> <i>xlist</i> <i>ylist</i> <i>every</i></dt> 
<dd>Draw a series of data as a whole. If symbols are asked for, draw them only for every Nth data point.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the new line belongs to.</dd> 
<dt>float <i>xlist</i> (in)</dt> 
<dd>List of X-coordinates for the data series.</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>List of Y-coordinates for the data series.</dd> 
<dt>int <i>every</i> (in)</dt> 
<dd>Optional argument stating how often a symbol (if any) should be drawn. If left out, use a simple heuristic: N = sqrt(number of data points).</dd>
</dl> <p>Other commands for <i>xy, x-log y, log-x-y, log-x-log-y plots</i> are <i>region</i> and <i>minmax</i> to draw filled polygons:</p>
<dl> 
<dt><b>$xyplot</b> region <i>series</i> <i>xlist</i> <i>ylist</i></dt> 
<dd>Draw a filled polygon (region). The configuration of the series influences the polygon as follows: <i>-fillcolour</i> is used to fill the polygon, <i>-colour</i> is used for the boundary (set it to {} if no boundary is required and <i>-width</i> determines the width of the boundary.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the new region belongs to.</dd> 
<dt>float <i>xlist</i> (in)</dt> 
<dd>List of X-coordinates for the region.</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>List of Y-coordinates for the region.</dd>
</dl> <dl> 
<dt><b>$xyplot</b> minmax <i>series</i> <i>xcrd</i> <i>ymin</i> <i>ymax</i></dt> 
<dd>Draw a filled strip representing a minimum and a maximum. The configuration of the series influences the polygon as follows: <i>-fillcolour</i> is used to fill the polygon, <i>-colour</i> is used for the boundary (set it to {} if no boundary is required and <i>-width</i> determines the width of the boundary. <p>The arguments <i>ymin</i> and <i>ymax</i> may be empty to get an extra vertex in the strip. If both are empty, a new strip is started. For best results, the x-coordinate should be specified in ascending order.</p> </dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the new min/max strip belongs to.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate for the strip.</dd> 
<dt>float <i>ymin</i> (in)</dt> 
<dd>The minimum y-coordinate for the strip.</dd> 
<dt>float <i>ymax</i> (in)</dt> 
<dd>The maximum y-coordinate for the strip.</dd>
</dl> <p><i>Note on histograms:</i></p>
<p>For histograms the x-coordinate that is given is interpreted to be the x-coordinate of the <i>right</i> side of the bar (or line segment). The first bar starts at the y-axis on the left. To completely fill the range of the x-axis, you should draw a bar at the maximum x-coordinate.</p>
<p>For histograms you can also use the <b>plotcumulative</b> command:</p>
<dl> 
<dt><b>$histogram</b> plotcumulative <i>series</i> <i>xcrd</i> <i>ycrd</i></dt> 

</dl>
<p>The arguments mean exactly the same as for the <b>plot</b> command, but the data are accumulated to the previous values.</p>
<p>For <i>xy plots</i>:</p>
<dl> 
<dt><b>$xyplot</b> trend <i>series</i> <i>xcrd</i> <i>ycrd</i></dt> 
<dd>Draw or update a trend line using the data given sofar.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the trend line belongs to.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the new data point</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>Y-coordinate of the new data point</dd>
</dl> <dl> 
<dt><b>$xyplot</b> rchart <i>series</i> <i>xcrd</i> <i>ycrd</i></dt> 
<dd>Draw data in the same way as the plot method, but with two lines added that indicate the expected range (+/- 3*standard deviation) of the data.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the data point belongs to.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the new data point</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>Y-coordinate of the new data point</dd>
</dl> <dl> 
<dt><b>$xyplot</b> interval <i>series</i> <i>xcrd</i> <i>ymin</i> <i>ymax</i> ?ycentr?</dt> 
<dd>Add a vertical error interval to the plot. The interval is drawn from ymin to ymax. If the ycentr argument is given, a symbol is drawn at that position.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the interval belongs to.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the interval</dd> 
<dt>float <i>ymin</i> (in)</dt> 
<dd>Minimum y-coordinate of the interval.</dd> 
<dt>float <i>ymax</i> (in)</dt> 
<dd>Maximum y-coordinate of the interval.</dd> 
<dt>float <i>ycentr</i> (in)</dt> 
<dd>Y-coordinate to draw the symbol at (optional)</dd>
</dl> <dl> 
<dt><b>$xyplot</b> box-and-whiskers <i>series</i> <i>xcrd</i> <i>ycrd</i></dt> 
<dd>Draw a box and whiskers in the plot. If the argument <i>xcrd</i> is a list of several values and the argument <i>ycrd</i> is a single value, a horizontal box is drawn with the quartiles determined from the list of values contained in <i>xcrd</i>. <p>If, instead, the argument <i>ycrd</i> contains a list of several values and the argument <i>xcrd</i> a single value, then a vertical box is drawn and the quartiles are determined from <i>ycrd</i>. (There must be exactly one list of several values. Otherwise an error is reported.)</p> <p>The option -boxwidth to the dataconfig command determines the width (or height) of the box (default: 10 pixels).</p> <p>The option -whiskers to the dataconfig command determines whether the whiskers are drawn to the extreme values (value: extremes), to 1.5 times the interquartile range (value: IQR or iqr), or not at all (value: none). If the value is 'IQR' (uppercase), then also extreme values will be shown (from 1.5 to 3 times the IQR as dots, above 3 times IQR as stars). If the value is 'iqr' (lowercase) no extreme values will be shown (default value: IQR).</p> <p>The option -whiskerwidth to the dataconfig command determines the thickness of the line that draws the whiskers (default: 1 pixel).</p> <p>The option -mediancolour to the dataconfig command determines the colour of the line used to draw the median within the box (default: same as -colour).</p> <p>The option -medianwidth to the dataconfig command determines the thickness of the line that draws the median within the box (default: 1 pixel).</p> </dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the box-and-whiskers belongs to.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the box or a list of values.</dd> 
<dt>float <i>ymin</i> (in)</dt> 
<dd>Y-coordinate of the box or a list of values.</dd>
</dl> <p>The box ends at the 1st and 3rd quartile, while the whiskers by default are plotted to span 1.5 IQR (interquartile range) from the 1st and 3rd quartile.</p>
<dl> 
<dt><b>$xyplot</b> violin <i>series</i> <i>xcrd</i> <i>ycrd</i></dt> 
<dd>Draw a violin plot based on the given data set. It is an alternative to the box and whiskers presentation. Just as with the box-and-whiskers subcommand, if the argument <i>xcrd</i> is a list of several values and the argument <i>ycrd</i> is a single value, a horizontal &quot;violin&quot; is drawn. <p>If, instead, the argument <i>ycrd</i> contains a list of several values and the argument <i>xcrd</i> a single value, then a vertical &quot;violin&quot; is drawn.</p> <p>The option -violinwidth to the dataconfig command determines the width (or height) of the violin (default: 50 pixels).</p> <p>The option -colour (-color) determines the outline colour and the option -fillcolour (-fillcolor) determines the colour by which the violin is filled (defaults: black and not filled).</p> </dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series to use.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the violin or a list of values.</dd> 
<dt>float <i>ymin</i> (in)</dt> 
<dd>Y-coordinate of the violin or a list of values.</dd>
</dl> <dl> 
<dt><b>$xyplot</b> vector <i>series</i> <i>xcrd</i> <i>ycrd</i> <i>ucmp</i> <i>vcmp</i></dt> 
<dd>Draw a vector in the plot. The vector can be given as either cartesian coordinates or as length/angle, where the angle is in degrees and is interpreted according to the mathematical convention or the nautical. (See the vectorconfig subcommand)</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series the vector belongs to. Determines the appearance and interpretation.</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the point where the arrow appears</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>Y-coordinate of the point where the arrow appears</dd> 
<dt>float <i>ucmp</i> (in)</dt> 
<dd>X-component or the length of the vector</dd> 
<dt>float <i>ycentr</i> (in)</dt> 
<dd>Y-component or the angle of the vector</dd>
</dl> <dl> 
<dt><b>$xyplot</b> vectorconfig <i>series</i> <b>-option</b> <i>value</i> ...</dt> 
<dd>] Set the vector drawing options for a particular series</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series the vector belongs to.</dd>
<dd>The options can be one of the following:</dd></dl> <dl> 
<dt><b>colour</b></dt> 
<dd>The colour of the arrow (default: black; synonym: color)</dd> 
<dt><b>scale</b> value</dt> 
<dd>The scale factor used to convert the length of the arrow into a number of pixels (default: 1.0)</dd> 
<dt><b>centred</b> onoff</dt> 
<dd>Logical value indicating that the xy-coordinates are to be used as the start of the arrow or as the centre (default: 0; synonym: centered)</dd> 
<dt><b>type</b> keyword</dt> 
<dd>Interpretation of the vector components. Can be &quot;cartesian&quot; (default), in which case the x- and y-components are expected, &quot;polar&quot; (the angle 0 coincides with the positive x-axis, 90 coincides with the positive y-axis) or &quot;nautical&quot; (0 is &quot;north&quot; and 90 is &quot;east&quot;).</dd>
</dl> 
<dl> 
<dt><b>$xyplot</b> dot <i>series</i> <i>xcrd</i> <i>ycrd</i> <i>value</i></dt> 
<dd>Draw a dot in the plot. The size and colour is determined by the value and by the options set for the series it belongs to. (See the dotconfig subcommand)</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series the dot belongs to. Determines size and colour</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the point where the arrow appears</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>Y-coordinate of the point where the arrow appears</dd> 
<dt>float <i>value</i> (in)</dt> 
<dd>Value determining size and colour</dd>
</dl> <dl> 
<dt><b>$xyplot</b> dotconfig <i>series</i> <b>-option</b> <i>value</i> ...</dt> 
<dd>] Set the dot drawing options for a particular series</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series the dot belongs to.</dd>
<dd>The options can be one of the following:</dd></dl> <dl> 
<dt><b>colour</b></dt> 
<dd>The colour of the dot if no scaling is used or the value exceeds the last limit of the classes.</dd> 
<dt><b>scale</b> value</dt> 
<dd>The scale factor used to convert the value into the radius of the dot in pixels (default: 1.0)</dd> 
<dt><b>radius</b> value</dt> 
<dd>The default radius of the dots, used if there is no scaling by value (in pixels; default: 3)</dd> 
<dt><b>scalebyvalue</b> onoff</dt> 
<dd>Determines whether the dots all have the same size or a size depending on the given value (default: on).</dd> 
<dt><b>outline</b> onoff</dt> 
<dd>Draw a black circle around the dot or not (default: on)</dd> 
<dt><b>classes</b> list</dt> 
<dd>Set the limits and the corresponding colours. For instance:</dd>
</dl> <pre>    $xyplot series1 -classes {0 blue 1 green} -colour red
</pre> <dl> 
 
<dd>will cause a blue dot to be drawn for values smaller than 0, a green dot for values larger/equal 0 but lower than 1 and a red dot for values larger/equal 1.</dd>
</dl>
<dl> 
<dt><b>3deffect</b> onoff</dt> 
<dd>Show a highlight in the dots, to mimick a 3D effect (default: off) <p>If there is no list of classes for the particular series, the dots are scaled by the value.</p> <p>You can combine the colouring by value and the scaling by value by setting a list of classes and setting the <i>scalebyvalue</i> option on.</p> </dd>
</dl> 
<dl> 
<dt><b>$xyplot</b> contourlines <i>xcrd</i> <i>ycrd</i> <i>values</i> ?classes?</dt> 
<dd>Draw contour lines for the values given on the grid. The grid is defined by the xcrd and ycrd arguments. The xcrd argument (resp. ycrd) is expected to be a matrix, implemented as a list of lists which gives the x-coordinates (resp. y-coordinates) of the grid cell corners. The function values are given at these corners. The number of rows in xcrd (resp. ycrd) is ny and each row contains nx values so that the total number of values in xcrd (resp. ycrd) is nx * ny. The classes determine which contour lines are drawn. If a value on one of the corners is missing, the contour lines in that cell will not be drawn. <p>Entries in the legend are drawn via the <i>legendisolines</i> subcommand.</p> </dd>
</dl> <dl> 
<dt>list <i>xcrd</i> (in)</dt> 
<dd>List of lists, each value is an x-coordinate for a grid cell corner</dd> 
<dt>list <i>ycrd</i> (in)</dt> 
<dd>List of lists, each value is an y-coordinate for a grid cell corner</dd> 
<dt>list <i>values</i> (in)</dt> 
<dd>List of lists, each value is the value at a grid cell corner</dd> 
<dt>list <i>classes</i> (in)</dt> 
<dd>List of class values or a list of lists of two elements (each inner list the class value and the colour to be used). If empty or missing, the classes are determined automatically. <p><i>Note:</i> The class values must enclose the whole range of values. <i>Note:</i> The xcrd argument is generally made of nypoints identical rows, while each row of ycrd is made with one single value.</p>  </dd>
</dl> <dl> 
<dt><b>$xyplot</b> contourlinesfunctionvalues <i>xvec</i> <i>yvec</i> <i>valuesmat</i> ?classes?</dt> 
<dd>Draw contour lines for the values given on the grid. The grid is defined by the xvec and yvec arguments. Here, xvec (resp. yvec) is a list of x-coordinates (resp. y-coordinates). The number of values in xvec (resp. yvec) is the number of points in the x-coordinate (resp. y-coordinate). The function values are given at these corners. The classes determine which contour lines are drawn. If a value on one of the corners is missing, the contour lines in that cell will not be drawn. <p>Entries in the legend are drawn via the <i>legendisolines</i> subcommand.</p> </dd>
</dl> <dl> 
<dt>list <i>xvec</i> (in)</dt> 
<dd>List of x-coordinates in increasing order.</dd> 
<dt>list <i>yvec</i> (in)</dt> 
<dd>List y-coordinates in increasing order.</dd> 
<dt>list <i>valuesmat</i> (in)</dt> 
<dd>List of ny lists of nx values, each value is the value at a grid cell corner. The total number of values is valuesmat is nx * ny.</dd> 
<dt>list <i>classes</i> (in)</dt> 
<dd>List of class values or a list of lists of two elements (each inner list the class value and the colour to be used). If empty or missing, the classes are determined automatically. <p><i>Note:</i> The class values must enclose the whole range of values.</p>  </dd>
</dl> <dl> 
<dt><b>$xyplot</b> contourfill <i>xcrd</i> <i>ycrd</i> <i>values</i> ?classes?</dt> 
<dd>Draw filled contours for the values given on the grid. (The use of this method is identical to the &quot;contourlines&quot; method). <p>Entries in the legend are drawn via the <i>legendshades</i> subcommand.</p> </dd> 
<dt><b>$xyplot</b> contourbox <i>xcrd</i> <i>ycrd</i> <i>values</i> ?classes?</dt> 
<dd>Draw the cells as filled quadrangles. The colour is determined from the average of the values on all four corners. <p>Entries in the legend are drawn via the <i>legendshades</i> subcommand.</p> </dd> 
<dt><b>$xyplot</b> colorMap <i>colours</i></dt> 
<dd>Set the colours to be used with the contour methods. The argument is either a predefined colourmap (grey/gray, jet, hot or cool) or a list of colours. When selecting the colours for actually drawing the contours, the given colours will be interpolated (based on the HLS scheme).</dd>
</dl> <dl> 
<dt>list <i>colours</i> (in)</dt> 
<dd>List of colour names or colour values or one of the predefined maps:</dd>
</dl> <ul> <li>grey or gray: gray colours from dark to light</li> <li>jet: rainbow colours</li> <li>hot: colours from yellow via red to darkred</li> <li>cool: colours from cyan via blue to magenta</li>
</ul> <dl> 
<dt><b>$xyplot</b> legendisolines <i>values</i> <i>classes</i></dt> 
<dd>Add the contour classes to the legend as coloured lines. The text indicates the values.</dd>
</dl> <dl> 
<dt>list <i>values</i> (in)</dt> 
<dd>The list of values as used for the actual drawing. This argument is used only if the list of classes is empty.</dd> 
<dt>list <i>values</i> (in)</dt> 
<dd>The list of classes as used for the actual drawing.</dd>
</dl> <dl> 
<dt><b>$xyplot</b> legendshades <i>values</i> <i>classes</i></dt> 
<dd>Add the contour classes to the legend as coloured rectangles. The text indicates the values.</dd>
</dl> <dl> 
<dt>list <i>values</i> (in)</dt> 
<dd>The list of values as used for the actual drawing. This argument is used only if the list of classes is empty.</dd> 
<dt>list <i>values</i> (in)</dt> 
<dd>The list of classes as used for the actual drawing.</dd>
</dl> <dl> 
<dt><b>$xyplot</b> grid <i>xcrd</i> <i>ycrd</i></dt> 
<dd>Draw the grid cells as lines connecting the (valid) grid points.</dd>
</dl> <dl> 
<dt>list <i>xcrd</i> (in)</dt> 
<dd>List of lists, each value is an x-coordinate for a grid cell corner</dd> 
<dt>list <i>ycrd</i> (in)</dt> 
<dd>List of lists, each value is an y-coordinate for a grid cell corner</dd>
</dl> 
<dl> 
<dt><b>$xyplot</b> xband <i>ymin</i> <i>ymax</i></dt> 
<dd>Draw a light grey band in the plot, ranging over the full x-axis. This can be used to indicate a &quot;typical&quot; range for the data.</dd>
</dl> <dl> 
<dt>float <i>ymin</i> (in)</dt> 
<dd>Lower bound for the band</dd> 
<dt>float <i>ymax</i> (in)</dt> 
<dd>Upper bound for the band</dd>
</dl> 
<dl> 
<dt><b>$xyplot</b> yband <i>xmin</i> <i>xmax</i></dt> 
<dd>Draw a light grey band in the plot, ranging over the full y-axis. This can be used to indicate a &quot;typical&quot; range for the data.</dd>
</dl> <dl> 
<dt>float <i>xmin</i> (in)</dt> 
<dd>Lower bound for the band</dd> 
<dt>float <i>xmax</i> (in)</dt> 
<dd>Upper bound for the band</dd>
</dl> 
<dl> 
<dt><b>$xyplot</b> labeldot <i>x</i> <i>y</i> <i>text</i> <i>orient</i></dt> 
<dd>Draw a label and a symbol in the plot. The label will appear near the symbol. The label will be drawn in grey, so as not to be too conspicuous. <p>You can configure the appearance of the symbol by using the data series name &quot;labeldot&quot;: <i>$w dataconfig labeldot -colour red -type symbol -symbol dot</i></p> </dd>
</dl> <dl> 
<dt>float <i>x</i> (in)</dt> 
<dd>X-coordinate of the symbol to be drawn</dd> 
<dt>float <i>y</i> (in)</dt> 
<dd>Y-coordinate of the symbol to be drawn</dd> 
<dt>string <i>text</i> (in)</dt> 
<dd>Text for the label</dd> 
<dt>string <i>orient</i> (in)</dt> 
<dd>Optional orientation (one of w, e, n, s) defining the position of the label with respect to the symbol. It defaults to w (so the label appears left of the symbol).</dd>
</dl> <p>For <i>polar plots</i>:</p>
<dl> 
<dt><b>$polarplot</b> plot <i>series</i> <i>radius</i> <i>angle</i></dt> 
<dd>Add a data point to the polar plot.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the new point belongs to.</dd> 
<dt>float <i>radius</i> (in)</dt> 
<dd>Radial coordinate of the new point.</dd> 
<dt>float <i>angle</i> (in)</dt> 
<dd>Angular coordinate of the new point (in degrees).</dd>
</dl> <p>For <i>wind rose diagrams</i>:</p>
<dl> 
<dt><b>$windrose</b> plot <i>data</i> <i>colour</i></dt> 
<dd>Draw the data contained in the <i>data</i> argument. The data are added to the existing spokes towards the outer circle.</dd>
</dl> <dl> 
<dt>list <i>data</i> (in)</dt> 
<dd>List of data (the length should correspond to the number of sectors)</dd> 
<dt>string <i>colour</i></dt> 
<dd>Colour in which the new segments will be drawn</dd>
</dl> <p>For <i>3D plots</i>:</p>
<dl> 
<dt><b>$plot3d</b> plotfunc <i>function</i></dt> 
<dd>Plot a function defined over two variables <b>x</b> and <b>y</b>. The resolution is determined by the set grid sizes (see the method <b>gridsize</b> for more information).</dd>
</dl> <dl> 
<dt>string <i>function</i> (in)</dt> 
<dd>Name of the procedure that calculates the z-value for the given x and y coordinates. The procedure has to accept two float arguments (x is first argument, y is second) and return a floating-point value.</dd>
</dl> 
<dl> 
<dt><b>$plot3d</b> plotfuncont <i>function</i> <i>contours</i></dt> 
<dd>Plot a function defined over two variables <b>x</b> and <b>y</b> using the contour levels in <b>contours</b> to colour the surface. The resolution is determined by the set grid sizes (see the method <b>gridsize</b> for more information).</dd>
</dl> <dl> 
<dt>string <i>function</i> (in)</dt> 
<dd>Name of the procedure that calculates the z-value for the given x and y coordinates. The procedure has to accept two float arguments (x is first argument, y is second) and return a floating-point value.</dd> 
<dt>list <i>contours</i> (in)</dt> 
<dd>List of values in ascending order that represent the contour levels (the boundaries between the colours in the contour map).</dd>
</dl> 
<dl> 
<dt><b>$plot3d</b> gridsize <i>nxcells</i> <i>nycells</i></dt> 
<dd>Set the grid size in the two directions. Together they determine how many polygons will be drawn for a function plot.</dd>
</dl> <dl> 
<dt>int <i>nxcells</i> (in)</dt> 
<dd>Number of grid cells in x direction. Has to be an integer number greater than zero.</dd> 
<dt>int <i>nycells</i> (in)</dt> 
<dd>Number of grid cells in y direction. Has to be an integer number greater than zero.</dd>
</dl> 
<dl> 
<dt><b>$plot3d</b> plotdata <i>data</i></dt> 
<dd>Plot a matrix of data.</dd>
</dl> <dl> 
<dt>list <i>data</i> (in)</dt> 
<dd>The data to be plotted. The data has to be provided as a nested list with 2 levels. The outer list contains rows, drawn in y-direction, and each row is a list whose elements are drawn in x-direction, for the columns. Example:  </dd>
</dl> <pre>    set data {
    {1.0 2.0 3.0}
    {4.0 5.0 6.0}
    }
</pre> 
<dl> 
<dt><b>$plot3d</b> interpolatedata <i>data</i> <i>contours</i></dt> 
<dd>Plot the data using bilinear interpolation with the contour levels in <b>contours</b> to colour the surface. The resolution is determined by the set grid sizes (see the method <b>gridsize</b> for more information).</dd>
</dl> <dl> 
<dt>list <i>data</i> (in)</dt> 
<dd>The data to be plotted, just as for the plotdata subcommand.</dd> 
<dt>list <i>contours</i> (in)</dt> 
<dd>List of values in ascending order that represent the contour levels (the boundaries between the colours in the contour map).</dd>
</dl> 
<dl> 
<dt><b>$plot3d</b> colour <i>fill</i> <i>border</i></dt> 
<dd>Configure the colour to use for polygon borders and inner area. <i>Note:</i> The &quot;color&quot; subcommand is a synonym.</dd>
</dl> <dl> 
<dt>color <i>fill</i> (in)</dt> 
<dd>The colour to use for filling the polygons.</dd> 
<dt>color <i>border</i> (in)</dt> 
<dd>The colour to use for the border of the polygons.</dd>
</dl> <dl> 
<dt><b>$plot3d</b> ribbon <i>yzpairs</i></dt> 
<dd>Plot a ribbon based on the pairs of yz-coordinates. The colours for the ribbon itself and the edge are taken from the colours option.</dd>
</dl> <dl> 
<dt>list <i>yzpairs</i> (in)</dt> 
<dd>List of pairs of yz-coordinates</dd>
</dl> <p>For 3D ribbon plots:</p>
<dl> 
<dt><b>$plot3d</b> plot <i>yzpairs</i></dt> 
<dd>Plot a ribbon based on the pairs of yz-coordinates. The colours for the ribbon itself and the edge are taken from the colours option.</dd>
</dl> <dl> 
<dt>list <i>yzpairs</i> (in)</dt> 
<dd>List of pairs of yz-coordinates</dd>
</dl> <p>For <i>xy plots</i>, <i>stripcharts</i>, <i>histograms</i>, <i>polar plots</i> and <i>ternary diagrams</i>:</p>
<dl> 
<dt><b>$xyplot</b> dataconfig <i>series</i> <b>-option</b> <i>value</i> ...</dt> 
<dd>Set the value for one or more options regarding the drawing of data of a specific series.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series whose configuration we are changing.</dd>
</dl> <p>The following options are allowed:</p> <dl> 
<dt><b>colour</b> c</dt> 
 
<dt><b>color</b> c</dt> 
<dd>The colour to be used when drawing the data series.</dd> 
<dt><b>type</b> enum</dt> 
<dd>The drawing mode chosen for the series. This can be one of <b>line</b>, <b>symbol</b>, or <b>both</b>.</dd> 
<dt><b>symbol</b> enum</dt> 
<dd>What kind of symbol to draw. The value of this option is ignored when the drawing mode <b>line</b> was chosen. This can be one of <b>plus</b>, <b>cross</b>, <b>circle</b>, <b>up</b> (triangle pointing up), <b>down</b> (triangle pointing down), <b>dot</b> (filled circle), <b>upfilled</b> or <b>downfilled</b> (filled triangles).</dd> 
<dt><b>radius</b> integer</dt> 
<dd>The size of the radius of the symbol. The total width of the symbol will be 2 times the radius size. The default radius is 4.</dd> 
<dt><b>width</b> integer</dt> 
<dd>The width of the line (if drawn) or the width of the polygon outline (if -filled).</dd> 
<dt><b>filled</b> enum</dt> 
<dd>Whether to fill the area above or below the data line or not. Can be one of: <b>no</b>, <b>up</b> or <b>down</b> (<b>SPECIAL EFFECTS</b>)</dd> 
<dt><b>fillcolour</b> colour</dt> 
<dd>Colour to use when filling the area associated with the data line.</dd> 
<dt><b>style</b> enum</dt> 
<dd>The style to be used for histograms:</dd>
</dl> <ul> <li><b>filled</b>: Fill the area under the data points with bars (default)</li> <li><b>spike</b>: Draw vertical lines from the y-axis (lower boundary) to the data point</li> <li><b>symbol</b>: Draw a symbol at the data point</li> <li><b>plateau</b>: Draw a horizontal line at the height of the data point</li> <li><b>stair</b>: Draw a continuous stair-like line connecting the data points</li>
</ul> <dl> 
<dt><b>smooth</b> boolean</dt> 
<dd>(Used with ternary diagrams) Whether to draw the lines and filled polygons with the smooth option on (rounded corners) or not.</dd>
</dl> <p>For <i>piecharts</i> and <i>spiral pies</i>:</p>
<dl> 
<dt><b>$pie</b> plot <i>data</i></dt> 
<dd>Fill a piechart.</dd>
</dl> <dl> 
<dt>list <i>data</i> (in)</dt> 
<dd>A list of pairs (labels and values). The values determine the relative size of the circle segments. The labels are drawn beside the circle.</dd>
</dl> <dl> 
<dt><b>$pie</b> colours <i>colour1</i> <i>colour2</i> ...</dt> 
<dd>Set the colours to be used.</dd>
</dl> <dl> 
<dt>color <i>colour1</i> (in)</dt> 
<dd>The first colour.</dd> 
<dt>color <i>colour2</i> (in)</dt> 
<dd>The second colour, and so on.</dd>
</dl> <dl> 
<dt><b>$pie</b> explode <i>segment</i></dt> 
<dd>Explode a segment (that is: move one segment out of the circle). If the segment is indicated as &quot;auto&quot;, then you can click on a segment. This will be exploded instead of any previously exploded segment.</dd>
</dl> <dl> 
<dt>int <i>segment</i></dt> 
<dd>The segment to be exploded or &quot;auto&quot; if you want to do this interactively.</dd>
</dl> <p>For <i>radial charts</i>:</p>
<dl> 
<dt><b>$radial</b> plot <i>data</i> <i>colour</i> <i>thickness</i></dt> 
<dd>Draw a new line in the radial chart</dd>
</dl> <dl> 
<dt>list <i>data</i> (in)</dt> 
<dd>A list of data (one for each spoke). The values determine the distance from the centre of the line connecting the spokes.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour for the line.</dd> 
<dt>int <i>thickness</i> (in)</dt> 
<dd>An optional argument for the thickness of the line.</dd>
</dl> <dl> 
<dt><b>$pie</b> colours <i>colour1</i> <i>colour2</i> ...</dt> 
<dd>Set the colours to be used.</dd>
</dl> <dl> 
<dt>color <i>colour1</i> (in)</dt> 
<dd>The first colour.</dd> 
<dt>color <i>colour2</i> (in)</dt> 
<dd>The second colour, and so on.</dd>
</dl> <p>For <i>vertical barcharts</i>:</p>
<dl> 
<dt><b>$barchart</b> plot <i>series</i> <i>ydata</i> <i>colour</i> ?dir? ?brightness?</dt> 
<dd>Add a data series to a barchart. The bars are tagged with a tag &quot;data_\$series&quot; to identify them.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series the values belong to.</dd> 
<dt>list <i>ydata</i> (in)</dt> 
<dd>A list of values, one for each x-axis label.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the bars.</dd> 
<dt>string <i>dir</i> (in)</dt> 
<dd>If given, &quot;top-down&quot; or &quot;bottom-up&quot;, to indicate the direction in which the colour changes. (If not given, a uniform colour is used).</dd> 
<dt>string <i>brightness</i> (in)</dt> 
<dd>If given, &quot;bright&quot; or &quot;dark&quot; (defaulting to &quot;bright&quot;). The colour will change to respectively white or black, depending on the direction.</dd>
</dl> <dl> 
<dt><b>$barchart</b> config <b>-option</b> <i>value</i> ...</dt> 
<dd>Set options for drawing the bars.</dd>
</dl> <dl> 
<dt><b>showvalues</b> boolean</dt> 
<dd>Whether to show the values or not (above the bars)</dd> 
<dt><b>valuefont</b> newfont</dt> 
<dd>Name of the font to use for the values</dd> 
<dt><b>valuecolour</b> colour</dt> 
<dd>Colour for the values</dd> 
<dt><b>valueformat</b> format</dt> 
<dd>Format string to use for formatting the values</dd>
</dl> <p>For <i>horizontal barcharts</i>:</p>
<dl> 
<dt><b>$barchart</b> plot <i>series</i> <i>xdata</i> <i>colour</i> ?dir? ?brightness?</dt> 
<dd>Add a data series to a barchart. The bars are tagged with a tag &quot;data_\$series&quot; to identify them.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series the values belong to.</dd> 
<dt>list <i>xdata</i> (in)</dt> 
<dd>A list of values, one for each y-axis label.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the bars.</dd> 
<dt>string <i>dir</i> (in)</dt> 
<dd>If given, &quot;left-right&quot; or &quot;right-left&quot;, to indicate the direction in which the colour changes. (If not given, a uniform colour is used).</dd> 
<dt>string <i>brightness</i> (in)</dt> 
<dd>If given, &quot;bright&quot; or &quot;dark&quot; (defaulting to &quot;bright&quot;). The colour will change to respectively white or black, depending on the direction.</dd>
</dl> <dl> 
<dt><b>$barchart</b> config <b>-option</b> <i>value</i> ...</dt> 
<dd>Set options for drawing the bars.</dd>
</dl> <dl> 
<dt><b>showvalues</b> boolean</dt> 
<dd>Whether to show the values or not (to the right of the bars)</dd> 
<dt><b>valuefont</b> newfont</dt> 
<dd>Name of the font to use for the values</dd> 
<dt><b>valuecolour</b> colour</dt> 
<dd>Colour for the values</dd> 
<dt><b>valueformat</b> format</dt> 
<dd>Format string to use for formatting the values</dd>
</dl> <p>For <i>3D barcharts</i>:</p>
<dl> 
<dt><b>$barchart</b> plot <i>label</i> <i>yvalue</i> <i>colour</i></dt> 
<dd>Add the next bar to the barchart.</dd>
</dl> <dl> 
<dt>string <i>label</i> (in)</dt> 
<dd>The label to be shown below the column.</dd> 
<dt>float <i>yvalue</i> (in)</dt> 
<dd>The value that determines the height of the column</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the column.</dd>
</dl> <dl> 
<dt><b>$barchart</b> config <b>-option</b> <i>value</i> ...</dt> 
<dd>Set one or more configuration parameters. The following options are supported:</dd>
</dl> <dl> 
<dt><b>usebackground</b> boolean</dt> 
<dd>Whether to draw walls to the left and to the back of the columns or not</dd> 
<dt><b>useticklines</b> boolean</dt> 
<dd>Whether to draw ticklines on the walls or not</dd> 
<dt><b>showvalues</b> boolean</dt> 
<dd>Whether to show the values or not</dd> 
<dt><b>labelfont</b> newfont</dt> 
<dd>Name of the font to use for labels</dd> 
<dt><b>labelcolour</b> colour</dt> 
<dd>Colour for the labels</dd> 
<dt><b>valuefont</b> newfont</dt> 
<dd>Name of the font to use for the values</dd> 
<dt><b>valuecolour</b> colour</dt> 
<dd>Colour for the values</dd>
</dl> <p>For <i>3D ribbon charts</i>:</p>
<dl> 
<dt><b>$ribbon</b> line <i>xypairs</i> <i>colour</i></dt> 
<dd>Plot the given xy-pairs as a ribbon in the chart</dd>
</dl> <dl> 
<dt>list <i>xypairs</i> (in)</dt> 
<dd>The pairs of x/y values to be drawn (the series is drawn as a whole)</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the ribbon.</dd>
</dl> <dl> 
<dt><b>$ribbon</b> area <i>xypairs</i> <i>colour</i></dt> 
<dd>Plot the given xy-pairs as a ribbon with a filled area in front. The effect is that of a box with the data as its upper surface.</dd>
</dl> <dl> 
<dt>list <i>xypairs</i> (in)</dt> 
<dd>The pairs of x/y values to be drawn (the series is drawn as a whole)</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the ribbon/area.</dd>
</dl> <p>For <i>boxplots</i>:</p>
<dl> 
<dt><b>$boxplot</b> plot <i>series</i> <i>label</i> <i>values</i></dt> 
<dd>Add a box-and-whisker to the plot. The dataconfig command can be used to customize the box-and-whisker (see the box-and-whiskers command for the xyplot for details).</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the box belongs to</dd> 
<dt>string <i>label</i> (in)</dt> 
<dd>The label along the x- or y-axis to which the data belong</dd> 
<dt>list <i>values</i> (in)</dt> 
<dd>List of raw values, the extent of the box and the whiskers will be determined from this list.</dd>
</dl> <dl> 
<dt><b>$boxplot</b> violin <i>series</i> <i>label</i> <i>values</i></dt> 
<dd>Add a &quot;violin&quot; to the plot. The dataconfig command can be used to customize the appearance (see the violin command for the xyplot for details).</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series to be used for settings</dd> 
<dt>string <i>label</i> (in)</dt> 
<dd>The label along the x- or y-axis to which the data belong</dd> 
<dt>list <i>values</i> (in)</dt> 
<dd>List of raw values, the extent of the box and the whiskers will be determined from this list.</dd>
</dl> <p>For <i>timecharts</i>:</p>
<dl> 
<dt><b>$timechart</b> period <i>text</i> <i>time_begin</i> <i>time_end</i> <i>colour</i></dt> 
<dd>Add a time period to the chart.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text describing the period.</dd> 
<dt>string <i>time_begin</i> (in)</dt> 
<dd>Start time of the period.</dd> 
<dt>string <i>time_end</i> (in)</dt> 
<dd>Stop time of the period.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the bar (defaults to black).</dd>
</dl> 
<dl> 
<dt><b>$timechart</b> addperiod <i>time_begin</i> <i>time_end</i> <i>colour</i></dt> 
<dd>Add a new period to the current row in the chart. This allows you to highlight several periods in the same row. No new text is drawn.</dd>
</dl> <dl> 
<dt>string <i>time_begin</i> (in)</dt> 
<dd>Start time of the period.</dd> 
<dt>string <i>time_end</i> (in)</dt> 
<dd>Stop time of the period.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the bar (defaults to black).</dd>
</dl> 
<dl> 
<dt><b>$timechart</b> milestone <i>text</i> <i>time</i> <i>colour</i></dt> 
<dd>Add a <i>milestone</i> (represented as an point-down triangle) to the chart.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text describing the milestone.</dd> 
<dt>string <i>time</i> (in)</dt> 
<dd>Time at which the milestone must be positioned.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the triangle (defaults to black).</dd>
</dl> 
<dl> 
<dt><b>$timechart</b> addmilestone <i>time</i> <i>colour</i></dt> 
<dd>Add another <i>milestone</i> to the current row in the chart.</dd>
</dl> <dl> 
<dt>string <i>time</i> (in)</dt> 
<dd>Time at which the milestone must be positioned.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the triangle (defaults to black).</dd>
</dl> 
<dl> 
<dt><b>$timechart</b> vertline <i>text</i> <i>time</i> <i>colour</i></dt> 
<dd>Add a vertical line (to indicate the start of the month for instance) to the chart in the specified colour.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text appearing at the top (an abbreviation of the date/time for instance).</dd> 
<dt>string <i>time</i> (in)</dt> 
<dd>Time at which the line must be positioned.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the line to be drawn (defaults to black)</dd>
</dl> <dl> 
<dt><b>$timechart</b> hscroll <i>scrollbar</i></dt> 
<dd>Connect a horizontal scrollbar to the chart. See also the section on scrolling.</dd>
</dl> <dl> 
<dt>widget <i>scrollbar</i> (in)</dt> 
<dd>The horizontal scrollbar that is to be connected to the chart</dd>
</dl> <dl> 
<dt><b>$timechart</b> vscroll <i>scrollbar</i></dt> 
<dd>Connect a vertical scrollbar to the chart. See also the section on scrolling.</dd>
</dl> <dl> 
<dt>widget <i>scrollbar</i> (in)</dt> 
<dd>The vertical scrollbar that is to be connected to the chart</dd>
</dl> <p>For <i>Gantt charts</i>:</p>
<dl> 
<dt><b>$ganttchart</b> task <i>text</i> <i>time_begin</i> <i>time_end</i> <i>completed</i></dt> 
<dd>Add a task with its period and level of completion to the chart. Returns a list of canvas items that can be used for further manipulations, like connecting two tasks.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text describing the task.</dd> 
<dt>string <i>time_begin</i> (in)</dt> 
<dd>Start time of the task.</dd> 
<dt>string <i>time_end</i> (in)</dt> 
<dd>Stop time of the task.</dd> 
<dt>float <i>completed</i> (in)</dt> 
<dd>The percentage of the task that is completed.</dd>
</dl> 
<dl> 
<dt><b>$ganttchart</b> milestone <i>text</i> <i>time</i> <i>colour</i></dt> 
<dd>Add a <i>milestone</i> (represented as an point-down triangle) to the chart.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text describing the milestone.</dd> 
<dt>string <i>time</i> (in)</dt> 
<dd>Time at which the milestone must be positioned.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the triangle (defaults to black).</dd>
</dl> 
<dl> 
<dt><b>$ganttchart</b> vertline <i>text</i> <i>time</i></dt> 
<dd>Add a vertical line (to indicate the start of the month for instance) to the chart.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text appearing at the top (an abbreviation of the date/time for instance).</dd> 
<dt>string <i>time</i> (in)</dt> 
<dd>Time at which the line must be positioned.</dd>
</dl> 
<dl> 
<dt><b>$ganttchart</b> connect <i>from</i> <i>to</i></dt> 
<dd>Add an arrow that connects the <i>from</i> task with the <i>to</i> task.</dd>
</dl> <dl> 
<dt>list <i>from</i> (in)</dt> 
<dd>The list of items returned by the &quot;task&quot; command that represents the task from which the arrow starts.</dd> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text summarising the tasks</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>One or more tasks (the lists returned by the &quot;task&quot; command). They are shifted down to make room for the summary.</dd> 
<dt>list <i>to</i> (in)</dt> 
<dd>The list of items returned by the &quot;task&quot; command that represents the task at which the arrow ends.</dd>
</dl> 
<dl> 
<dt><b>$ganttchart</b> summary <i>text</i> <i>args</i></dt> 
<dd>Add a summary item that spans all the tasks listed. The graphical representation is a thick bar running from the leftmost task to the rightmost. <p>Use this command before connecting the tasks, as the arrow would not be shifted down!</p> </dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>The text summarising the tasks</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>One or more tasks (the lists returned by the &quot;task&quot; command). They are shifted down to make room for the summary.</dd>
</dl> 
<dl> 
<dt><b>$ganttchart</b> color <i>keyword</i> <i>newcolor</i></dt> 
<dd>Set the colour of a part of the Gantt chart. These colours hold for all items of that type.</dd>
</dl> <dl> 
<dt>string <i>keyword</i> (in)</dt> 
<dd>The keyword indicates which part of the Gantt chart to change:</dd>
</dl> <ul> <li>description - the colour of the descriptive text</li> <li>completed - the colour of the filled bar representing the completed part of a task</li> <li>left - the colour for the part that is not yet completed</li> <li>odd - the background colour for the odd entries</li> <li>even - the background colour for the even entries</li> <li>summary - the colour for the summary text</li> <li>summarybar - the colour for the bar for a summary</li>
</ul> <dl> 
<dt>string <i>newcolor</i> (in)</dt> 
<dd>The new colour for the chosen items.</dd>
</dl> 
<dl> 
<dt><b>$ganttchart</b> font <i>keyword</i> <i>newfont</i></dt> 
<dd>Set the font of a part of the Gantt chart. These fonts hold for all items of that type.</dd>
</dl> <dl> 
<dt>string <i>keyword</i> (in)</dt> 
<dd>The keyword indicates which part of the Gantt chart to change:</dd>
</dl> <ul> <li>description - the font used for descriptive text</li> <li>summary - the font used for summaries</li> <li>scale - the font used for the time scale</li>
</ul> <dl> 
<dt>string <i>newfont</i> (in)</dt> 
<dd>The new font for the chosen items.</dd>
</dl> <dl> 
<dt><b>$ganttchart</b> hscroll <i>scrollbar</i></dt> 
<dd>Connect a horizontal scrollbar to the chart. See also the section on scrolling.</dd>
</dl> <dl> 
<dt>widget <i>scrollbar</i> (in)</dt> 
<dd>The horizontal scrollbar that is to be connected to the chart</dd>
</dl> <dl> 
<dt><b>$ganttchart</b> vscroll <i>scrollbar</i></dt> 
<dd>Connect a vertical scrollbar to the chart. See also the section on scrolling.</dd>
</dl> <dl> 
<dt>widget <i>scrollbar</i> (in)</dt> 
<dd>The vertical scrollbar that is to be connected to the chart</dd>
</dl> <p>For <i>isometric plots</i> (to be extended):</p>
<dl> 
<dt><b>$isoplot</b> plot rectangle <i>x1</i> <i>y1</i> <i>x2</i> <i>y2</i> <i>colour</i></dt> 
<dd>Plot the outlines of a rectangle.</dd>
</dl> <dl> 
<dt>float <i>x1</i> (in)</dt> 
<dd>Minimum x coordinate of the rectangle to be drawn.</dd> 
<dt>float <i>y1</i> (in)</dt> 
<dd>Minimum y coordinate of the rectangle.</dd> 
<dt>float <i>x2</i> (in)</dt> 
<dd>Maximum x coordinate of the rectangle to be drawn.</dd> 
<dt>float <i>y2</i> (in)</dt> 
<dd>Maximum y coordinate of the rectangle.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the rectangle.</dd>
</dl> 
<dl> 
<dt><b>$isoplot</b> plot filled-rectangle <i>x1</i> <i>y1</i> <i>x2</i> <i>y2</i> <i>colour</i></dt> 
<dd>Plot a rectangle filled with the given colour.</dd>
</dl> <dl> 
<dt>float <i>x1</i> (in)</dt> 
<dd>Minimum x coordinate of the rectangle to be drawn.</dd> 
<dt>float <i>y1</i> (in)</dt> 
<dd>Minimum y coordinate of the rectangle.</dd> 
<dt>float <i>x2</i> (in)</dt> 
<dd>Maximum x coordinate of the rectangle to be drawn.</dd> 
<dt>float <i>y2</i> (in)</dt> 
<dd>Maximum y coordinate of the rectangle.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the rectangle.</dd>
</dl> 
<dl> 
<dt><b>$isoplot</b> plot circle <i>xc</i> <i>yc</i> <i>radius</i> <i>colour</i></dt> 
<dd>Plot the outline of a circle.</dd>
</dl> <dl> 
<dt>float <i>xc</i> (in)</dt> 
<dd>X coordinate of the circle's centre.</dd> 
<dt>float <i>yc</i> (in)</dt> 
<dd>Y coordinate of the circle's centre.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the circle.</dd>
</dl> 
<dl> 
<dt><b>$isoplot</b> plot filled-circle <i>xc</i> <i>yc</i> <i>radius</i> <i>colour</i></dt> 
<dd>Plot a circle filled with the given colour.</dd>
</dl> <dl> 
<dt>float <i>xc</i> (in)</dt> 
<dd>X coordinate of the circle's centre.</dd> 
<dt>float <i>yc</i> (in)</dt> 
<dd>Y coordinate of the circle's centre.</dd> 
<dt>color <i>colour</i> (in)</dt> 
<dd>The colour of the circle.</dd>
</dl> <p>For <i>tables</i> you can use the following subcommands:</p>
<dl> 
<dt><b>$table</b> row <i>items</i></dt> 
<dd>Draw a single row of items. The appearance of the items can be controlled explicitly via the format command.</dd>
</dl> <dl> 
<dt>list <i>items</i> (in)</dt> 
<dd>List of text items to be drawn, one per column</dd>
</dl> <dl> 
<dt><b>$table</b> separator</dt> 
<dd>Draw a horizontal line to separate two rows</dd> 
<dt><b>$table</b> formatcommand <i>procname</i></dt> 
<dd>Set the procedure that controls the formatting of items. By default items are simply drawn as centered text.</dd>
</dl> <dl> 
<dt>string <i>procname</i> (in)</dt> 
<dd>Name of the procedure to be used. Its signature is:</dd>
</dl> <pre>proc procname {table widget row column value} {...}
</pre> <dl> 
 
<dd>Use the cellconfigure subcommand to set the attributes per cell.</dd>
</dl> <dl> 
<dt><b>$table</b> cellconfigure <i>args</i></dt> 
<dd>Set the attributes for the next cell(s) to be drawn.</dd>
</dl> <dl> 
<dt>list <i>args</i> (in)</dt> 
<dd>Key-value pairs: -background sets the background colour of the cells, -cell sets the foreground colour, -font sets the text font, -anchor sets the position of the text within the cell and -justify controls the layout of multiline text.</dd>
</dl> <p>For <i>ternary diagrams</i> you can use the following subcommands:</p>
<dl> 
<dt><b>$ternary</b> plot <i>series</i> <i>xcrd</i> <i>ycrd</i> <i>zcrd</i> <i>text</i> <i>dir</i></dt> 
<dd>Draw a single data point with a label. The three coordinates are scaled so that a unique point in the triangle results. A label is drawn next to it.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the point belongs to (used to determine colour and symbol)</dd> 
<dt>float <i>xcrd</i> (in)</dt> 
<dd>X-coordinate of the data point (refers to the lower-left corner).</dd> 
<dt>float <i>ycrd</i> (in)</dt> 
<dd>Y-coordinate of the data point (refers to the lower-right corner).</dd> 
<dt>float <i>zcrd</i> (in)</dt> 
<dd>Z-coordinate of the data point (refers to the top corner).</dd> 
<dt>string <i>text</i> (in)</dt> 
<dd>Label describing the data point.</dd> 
<dt>string <i>dir</i> (in)</dt> 
<dd>Optional string indicating the direction in which to plot the label (e, n, etc.)</dd>
</dl> <dl> 
<dt><b>$ternary</b> line <i>series</i> <i>coords</i></dt> 
<dd>Draw a continuous line based on the given coordinates (triplets).</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the line belongs to (used to determine colour and smoothness)</dd> 
<dt>list <i>coords</i> (in)</dt> 
<dd>The coordinates of the points that determine the line (note that a point is defined by three coordinates).</dd>
</dl> <dl> 
<dt><b>$ternary</b> fill <i>series</i> <i>coords</i></dt> 
<dd>Draw a filled polygon based on the given coordinates (triplets).</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the data series the polygon belongs to (used to determine colour and smoothness)</dd> 
<dt>list <i>coords</i> (in)</dt> 
<dd>The coordinates of the points that determine the polygon (note that a point is defined by three coordinates).</dd>
</dl> <dl> 
<dt><b>$ternary</b> text <i>xtext</i> <i>ytext</i> <i>ztext</i></dt> 
<dd>Draw text at the three corners of the diagram to identify the components.</dd>
</dl> <dl> 
<dt>string <i>xtext</i> (in)</dt> 
<dd>Text to be plotted at the lower-left corner</dd> 
<dt>string <i>ytext</i> (in)</dt> 
<dd>Text to be plotted at the lower-right corner</dd> 
<dt>string <i>ztext</i> (in)</dt> 
<dd>Text to be plotted at the top corner</dd>
</dl> <dl> 
<dt><b>$ternary</b> ticklines <i>colour</i></dt> 
<dd>Draw ticklines to facilitate reading off the diagram.</dd>
</dl> <dl> 
<dt>string <i>colour</i> (in)</dt> 
<dd>Optional argument used as the colour of the ticklines. Defaults to grey.</dd>
</dl> <p>For <i>status timeline plots</i> you can use the following subcommands:</p>
<dl> 
<dt><b>$timeline</b> plot <i>series</i> <i>item</i> <i>start</i> <i>stop</i> <i>color</i></dt> 
<dd>Draw a bar in the given colour from <i>start</i> to <i>stop</i> for the item <i>item</i>. The item is a convenient label - there is no relation to the labels along the axis. The items are drawn from bottom to top.</dd>
</dl> <dl> 
<dt>string <i>item</i> (in)</dt> 
<dd>Name to identify the bar. See remark above.</dd> 
<dt>float <i>start</i> (in)</dt> 
<dd>X-coordinate (or time) at which the bar starts</dd> 
<dt>float <i>stop</i> (in)</dt> 
<dd>X-coordinate (or time) at which the bar stops</dd> 
<dt>string <i>color</i> (in)</dt> 
<dd>Colour to use for the bar. Defaults to black.</dd>
</dl> <dl> 
<dt><b>$timeline</b> vertline <i>text</i> <i>time</i> <i>args</i></dt> 
<dd>Draw a vertical line to indicate a significant moment.</dd>
</dl> <dl> 
<dt>string <i>text</i> (in)</dt> 
<dd>Text to identify the moment.</dd> 
<dt>float <i>time</i> (in)</dt> 
<dd>X-coordinate (or time) at which the line is to be drawn</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Individual optional arguments that will be passed to the <i>create line</i> subcommand of the underlying canvas. This way you can set the colour or the line width of the vertical line.</dd>
</dl> <p>For <i>dendrograms</i> there is one specific subcommand:</p>
<dl> 
<dt><b>$dendrogram</b> plot <i>series</i> <i>data</i></dt> 
<dd>Draw a dendrogram according to the options given or implied when the dendrogram command was created. The &quot;series&quot; name allows you to select the colour of the branches (-colour/-color) as well as the colour and font of the labels (-labelcolour/-labelcolor and -labelfont).</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the set of options to draw the dendrogram with.</dd> 
<dt>list <i>data</i> (in)</dt> 
<dd>Nested list, describing the tree structure. See the <i>createDendrogram</i> command.</dd>
</dl> <h2>COORDINATE TRANSFORMATIONS</h2>
<p>Besides the commands that deal with the plots and charts directly, there are a number of commands that can be used to convert world coordinates to pixels and vice versa. These include:</p>
<dl> 
<dt><b>::Plotchart::viewPort</b> <i>w</i> <i>pxmin</i> <i>pymin</i> <i>pxmax</i> <i>pymax</i></dt> 
<dd>Set the viewport for window <i>w</i>. Should be used in cooperation with <b>::Plotchart::worldCoordinates</b>.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the window (canvas widget) in question.</dd> 
<dt>float <i>pxmin</i> (in)</dt> 
<dd>Left-most pixel coordinate.</dd> 
<dt>float <i>pymin</i> (in)</dt> 
<dd>Top-most pixel coordinate (remember: the vertical pixel coordinate starts with 0 at the top!).</dd> 
<dt>float <i>pxmax</i> (in)</dt> 
<dd>Right-most pixel coordinate.</dd> 
<dt>float <i>pymax</i> (in)</dt> 
<dd>Bottom-most pixel coordinate.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::worldCoordinates</b> <i>w</i> <i>xmin</i> <i>ymin</i> <i>xmax</i> <i>ymax</i></dt> 
<dd>Set the extreme world coordinates for window <i>w</i>. The world coordinates need not be in ascending order (i.e. xmin can be larger than xmax, so that a reversal of the x-axis is achieved).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the window (canvas widget) in question.</dd> 
<dt>float <i>xmin</i> (in)</dt> 
<dd>X-coordinate to be mapped to left side of viewport.</dd> 
<dt>float <i>ymin</i> (in)</dt> 
<dd>Y-coordinate to be mapped to bottom of viewport.</dd> 
<dt>float <i>xmax</i> (in)</dt> 
<dd>X-coordinate to be mapped to right side of viewport.</dd> 
<dt>float <i>ymax</i> (in)</dt> 
<dd>Y-coordinate to be mapped to top side of viewport.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::world3DCoordinates</b> <i>w</i> <i>xmin</i> <i>ymin</i> <i>zmin</i> <i>xmax</i> <i>ymax</i> <i>zmax</i></dt> 
<dd>Set the extreme three-dimensional world coordinates for window <i>w</i>. The world coordinates need not be in ascending order (i.e. xmin can be larger than xmax, so that a reversal of the x-axis is achieved).</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the window (canvas widget) in question.</dd> 
<dt>float <i>xmin</i> (in)</dt> 
<dd>X-coordinate to be mapped to front side of the 3D viewport.</dd> 
<dt>float <i>ymin</i> (in)</dt> 
<dd>Y-coordinate to be mapped to left side of the viewport.</dd> 
<dt>float <i>zmin</i> (in)</dt> 
<dd>Z-coordinate to be mapped to bottom of viewport.</dd> 
<dt>float <i>xmax</i> (in)</dt> 
<dd>X-coordinate to be mapped to back side of viewport.</dd> 
<dt>float <i>ymax</i> (in)</dt> 
<dd>Y-coordinate to be mapped to right side of viewport.</dd> 
<dt>float <i>zmax</i> (in)</dt> 
<dd>Z-coordinate to be mapped to top side of viewport.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::coordsToPixel</b> <i>w</i> <i>x</i> <i>y</i></dt> 
<dd>Return a list of pixel coordinates valid for the given window.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas alias (as returned by [\$anyplot canvas]) in question.</dd> 
<dt>float <i>x</i> (in)</dt> 
<dd>X-coordinate to be mapped.</dd> 
<dt>float <i>y</i> (in)</dt> 
<dd>Y-coordinate to be mapped.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::coords3DToPixel</b> <i>w</i> <i>x</i> <i>y</i> <i>z</i></dt> 
<dd>Return a list of pixel coordinates valid for the given window.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas alias (as returned by [\$anyplot canvas]) in question.</dd> 
<dt>float <i>x</i> (in)</dt> 
<dd>X-coordinate to be mapped.</dd> 
<dt>float <i>y</i> (in)</dt> 
<dd>Y-coordinate to be mapped.</dd> 
<dt>float <i>y</i> (in)</dt> 
<dd>Z-coordinate to be mapped.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::polarCoordinates</b> <i>w</i> <i>radmax</i></dt> 
<dd>Set the extreme polar coordinates for window <i>w</i>. The angle always runs from 0 to 360 degrees and the radius starts at 0. Hence you only need to give the maximum radius. <i>Note:</i> If the viewport is not square, this procedure will not adjust the extremes, so that would result in an elliptical plot. The creation routine for a polar plot always determines a square viewport.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas alias (as returned by [\$anyplot canvas]) in question.</dd> 
<dt>float <i>radmax</i> (in)</dt> 
<dd>Maximum radius.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::polarToPixel</b> <i>w</i> <i>rad</i> <i>phi</i></dt> 
<dd>Wrapper for a call to <b>::Plotchart::coordsToPixel</b>. <i>Note:</i> This procedure has been deprecated - you should use the procedure <b>::Plotchart::coordsToPixel</b> instead.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas alias (as returned by [\$anyplot canvas]) in question.</dd> 
<dt>float <i>rad</i> (in)</dt> 
<dd>Radius of the point.</dd> 
<dt>float <i>phi</i> (in)</dt> 
<dd>Angle to the positive x-axis.</dd>
</dl> 
<dl> 
<dt><b>::Plotchart::pixelToCoords</b> <i>w</i> <i>x</i> <i>y</i></dt> 
<dd>Return a list of world coordinates valid for the given window.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas alias (as returned by [\$anyplot canvas]) in question.</dd> 
<dt>float <i>x</i> (in)</dt> 
<dd>X-pixel to be mapped.</dd> 
<dt>float <i>y</i> (in)</dt> 
<dd>Y-pixel to be mapped.</dd>
</dl> <dl> 
<dt><b>::Plotchart::pixelToIndex</b> <i>w</i> <i>x</i> <i>y</i></dt> 
<dd>Return the index of the pie segment containing the pixel coordinates (x,y)</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the canvas alias (as returned by [\$anyplot canvas]) in question, holding a piechart.</dd> 
<dt>float <i>x</i> (in)</dt> 
<dd>X-pixel to be mapped.</dd> 
<dt>float <i>y</i> (in)</dt> 
<dd>Y-pixel to be mapped.</dd>
</dl> <p>Furthermore there is a routine to determine &quot;pretty&quot; numbers for use with an axis:</p>
<dl> 
<dt><b>::Plotchart::determineScale</b> <i>xmin</i> <i>xmax</i> <i>inverted</i></dt> 
<dd>Determine &quot;pretty&quot; numbers from the given range and return a list containing the minimum, maximum and stepsize that can be used for a (linear) axis.</dd>
</dl> <dl> 
<dt>float <i>xmin</i> (in)</dt> 
<dd>Rough minimum value for the scaling</dd> 
<dt>float <i>xmax</i> (in)</dt> 
<dd>Rough maximum value for the scaling.</dd> 
<dt>boolean <i>inverted</i> (in)</dt> 
<dd>Optional argument: if 1, then the returned list produces an inverted axis. Defaults to 0 (the axis will be from minimum to maximum)</dd>
</dl> <dl> 
<dt><b>::Plotchart::determineScaleFromList</b> <i>values</i> <i>inverted</i></dt> 
<dd>Determine &quot;pretty&quot; numbers from the given list of values and return a list containing the minimum, maximum and stepsize that can be used for a (linear) axis.</dd>
</dl> <dl> 
<dt>float <i>values</i> (in)</dt> 
<dd>List of values that will be examined. May contain missing values (empty strings)</dd> 
<dt>boolean <i>inverted</i> (in)</dt> 
<dd>Optional argument: if 1, then the returned list produces an inverted axis. Defaults to 0 (the axis will be from minimum to maximum)</dd>
</dl> <h2>MISSING VALUES</h2>
<p>Often data that need to be plotted contain gaps - in a series of measurement data, they can occur because the equipment failed, a sample was not collected correctly or for many other reasons. The <i>Plotchart</i> handles these gaps by assuming that one or both coordinates of such data points are an empty string:</p> <pre>    #
    # Create the plot with its x- and y-axes
    #
    set s [::Plotchart::createXYPlot .c {0.0 100.0 10.0} {0.0 100.0 20.0}]
    foreach {x y} {0.0 32.0 10.0 {} 25.0 60.0 78.0 11.0 } {
        $s plot series1 $x $y
    }
</pre><p>The effect varies according to the type of plot:</p><ul> <li>For xy-plots, radial plots and strip charts the missing data point causes a gap in the line through the points.</li> <li>For barchats, missing values are treated as if a value of zero was given.</li> <li>For time charts and Gantt charts missing values cause errors - there is no use for them there.</li>
</ul> <h2>OTHER OUTPUT FORMATS</h2>
<p>Besides output to the canvas on screen, the module is capable, via <b>canvas postscript</b>, of producing PostScript files. One may wonder whether it is possible to extend this set of output formats and the answer is &quot;yes&quot;. This section tries to sum up the aspects of using this module for another sort of output.</p>
<p>One way you can create output files in a different format, is by examining the contents of the canvas after everything has been drawn and render that contents in the right form. This is probably the easiest way, as it involves nothing more than the re-creation of all the elements in the plot that are already there.</p>
<p>The drawback of that method is that you need to have a display, which is not always the case if you run a CGI server or something like that.</p>
<p>An alternative is to emulate the canvas command. For this to work, you need to know which canvas subcommands are used and what for. Obviously, the <i>create</i> subcommand is used to create the lines, texts and other items. But also the <i>raise</i> and <i>lower</i> subcommands are used, because with these the module can influence the drawing order - important to simulate a clipping rectangle around the axes. (The routine DrawMask is responsible for this - if the output format supports proper clipping areas, then a redefinition of this routine might just solve this).</p>
<p>Furthermore, the module uses the <i>cget</i> subcommand to find out the sizes of the canvas. A more mundane aspect of this is that the module currently assumes that the text is 14 pixels high and that 80 pixels in width suffice for the axis' labels. No &quot;hook&quot; is provided to customise this.</p>
<p>In summary:</p>
<ul> <li>Emulate the <i>create</i> subcommand to create all the items in the correct format</li> <li>Emulate the <i>cget</i> subcommand for the options -width and -height to allow the correct calculation of the rectangle's position and size</li> <li>Solve the problem of <i>raising</i> and <i>lowering</i> the items so that they are properly clipped, for instance by redefining the routine DrawMask.</li> <li>Take care of the currently fixed text size properties</li>
</ul> <h2>SPECIAL EFFECTS</h2>
<p>As an example of some special effects you can achieve, here is the code for a plot where the area below the data line varies in colour:</p> <pre>canvas .c  -background white -width 400 -height 200
pack .c -fill both
set s [::Plotchart::createXYPlot .c {0.0 100.0 10.0} {0.0 100.0 20.0}]
$s background gradient green top-down
$s dataconfig series1 -filled up -fillcolour white
$s plot series1  0.0 20.0
$s plot series1 10.0 20.0
$s plot series1 30.0 50.0
$s plot series1 35.0 45.0
$s plot series1 45.0 25.0
$s plot series1 75.0 55.0
$s plot series1 100.0 55.0
$s plaintext 30.0 60.0 &quot;Peak&quot; south
</pre><p>The trick is to fill the background with a colour that changes from green at the top to white at the bottom. Then the area above the data line is filled with a white polygon. Thus the green shading varies with the height of the line.</p><h2>ROOM FOR IMPROVEMENT</h2>
<p>In this version there are a lot of things that still need to be implemented:</p>
<dl> 
<dt>•</dt> 
<dd>More robust handling of incorrect calls (right now the procedures may fail when called incorrectly):</dd>
</dl> <ul> <li>The axis drawing routines can not handle inverse axes right now.</li> <li>If the user provides an invalid date/time string, the routines simply throw an error.</li>
</ul> <h2>RESIZING</h2>
<p><b>Plotchart</b> has not been designed to create plots and charts that keep track of the data that are put in. This means that if an application needs to allow the user to resize the window holding the plot or chart, it must take care to redraw the complete plot.</p>
<p>The code below is a simple example of how to do that:</p> <pre>package require Plotchart
grid [canvas .c -background white] -sticky news
grid columnconfigure . 0 -weight 1
grid rowconfigure . 0 -weight 1
bind .c &lt;Configure&gt; {doResize}
proc doPlot {} {
    #
    # Clean up the contents (see also the note below!)
    #
    .c delete all
    #
    # (Re)draw the bar chart
    #
    set p [::Plotchart::createBarchart .c {x y z} {0 100 10} 3]
    $p plot R {10 30 40} red
    $p plot G {30 40 60} green
}
proc doResize {} {
    global redo
    #
    # To avoid redrawing the plot many times during resizing,
    # cancel the callback, until the last one is left.
    #
    if { [info exists redo] } {
        after cancel $redo
    }
    set redo [after 50 doPlot]
}</pre><p><i>Please note:</i> The code above will work fine for barcharts and many other types of plots, but as <b>Plotchart</b> keeps some private information for xy plots, more is needed in these cases. This actually requires a command &quot;destroyPlot&quot; to take care of such details. A next version of <b>Plotchart</b> may have that.</p><p>Alternatively, you can use the <b>xyplot</b> package which is built on top of Plotchart. This package supports zooming in and zooming out, as well as resizing the plot as a whole. Here is a small demonstration program:</p> <pre># xyplot_demo.tcl --
#     Demonstration of the xyplot package
#
package require xyplot
set xydata1 {}
set xydata2 {}
set xydata3 {}
set xydata4 {}
for { set i 0 } { $i &lt; 1024 } { incr i } {
    lappend xydata1 [expr {$i-1000}] [expr {$i * sin($i/4096.0*3.1415*2) * (sin($i/256.0*3.1415*2))}]
    lappend xydata2 [expr {$i-1000}] [expr {$i * sin($i/4096.0*3.1415*2) * (sin($i/256.0*3.1415*2) + 0.25 * sin($i/256.0*3.1415*6))}]
    lappend xydata3 [expr {$i-1000}] [expr {$i * sin($i/4096.0*3.1415*2) * (sin($i/256.0*3.1415*2) + 0.25 * sin($i/256.0*3.1415*6) + 0.0625 * sin($i/256.0*3.1415*10))}]
    lappend xydata4 [expr {$i-1000}] [expr {$i * sin($i/4096.0*3.1415*2) * (sin($i/256.0*3.1415*2) + 0.25 * sin($i/256.0*3.1415*6) + 0.0625 * sin($i/256.0*3.1415*10) + 0.015625 * sin($i/256.0*3.1415*14))}]
}
set xyp [xyplot .xyp -xformat &quot;%5.0f&quot; -yformat &quot;%5.0f&quot; -title &quot;XY plot testing&quot; -background gray90]
pack $xyp -fill both -expand true
set s1 [$xyp add_data sf1 $xydata1 -legend &quot;Serie 1 data&quot; -color red]
set s2 [$xyp add_data sf2 $xydata2 -legend &quot;Serie 2 data&quot; -color green]
set s3 [$xyp add_data sf3 $xydata3 -legend &quot;Serie 3 data&quot; -color blue]
set s4 [$xyp add_data sf4 $xydata4 -legend &quot;Serie 4 data&quot; -color orange]
set xyp2 [xyplot .xyp2 -xticks 8 -yticks 4 -yformat %.2f -xformat %.0f]
pack $xyp2 -fill both -expand true
set s1 [$xyp2 add_data sf1 $xydata1]
set s2 [$xyp2 add_data sf2 $xydata2]
set s3 [$xyp2 add_data sf3 $xydata3]
set s4 [$xyp2 add_data sf4 $xydata4]
</pre><p>Zooming in is done by selecting a rectangle with the left mouse button pressed. Zooming out is done by pressing the right mouse button. If you resize the window, the canvases inside are resized too. If you zoom in, you can scroll the plot via the scrollbars that are automatically attached.</p><h2>ZOOMING IN</h2>
<p>As the Plotchart package does not keep track of the data itself, rescaling an existing plot - for instance when zooming in - would have to be done by redefining the plot and redrawing the data. However, the canvas widget offers a way out by scaling and moving items, so that zooming in becomes a bit simpler.</p>
<p>Whether zooming is indeed useful, depends on the type of plot. Currently it is defined for XY-plots only. The method is called &quot;rescale&quot; and simply redraws the axes and scales and moves the data items so that they conform to the new axes. The drawback is that any symbols are scaled by the same amount. The rescale method works best for plots that only have lines, not symbols.</p>
<p>The method works very simply:</p> <pre>   $p rescale {newxmin newxmax newxstep} {newymin newymax newystep}
</pre> <h2>CONFIGURATION OPTIONS AND OTHER COMMANDS</h2>
<p>The commands <b>plotconfig</b> and <b>plotstyle</b> can be used to set all manner of options. The command <b>eraseplot</b> can be used to completely erase a plot or chart. The syntax of these commands is:</p>
<dl> 
<dt><b>::Plotchart::plotconfig</b> <i>charttype</i> <i>component</i> <i>property</i> <i>value</i></dt> 
<dd>Set a new value for the property of a component in a particular chart or plot type or query its current value. Changed properties only have effect for the consecutive plots, not for the ones already created. Each argument is optional. <p><i>Note:</i> The <b>plotstyle</b> command offers a more flexible way to control the configuration options.</p> </dd>
</dl> <dl> 
<dt>string <i>charttype</i> (in)</dt> 
<dd>The type of chart or plot (see the configuration type that is mentioned for each create command). If not given or empty, a list of chart types is returned. If it is given, the properties for that particular type are used.</dd> 
<dt>string <i>component</i> (in)</dt> 
<dd>The component of the plot/chart: leftaxis, rightaxis, background, margin and so on. If not given or empty, a list of components is returned. If it is given, the properties for that particular component will be set for that particular type of chart.</dd> 
<dt>string <i>property</i> (in)</dt> 
<dd>The property of the component of the plot/chart: textcolor, thickness of the axis line, etc. If not given or empty, a list of properties is returned. If it is given, that particular property for that particular component will be set for that particular type of chart.</dd> 
<dt>string <i>value</i> (in)</dt> 
<dd>The new value for the property. If empty, the current value is returned. If the value is &quot;default&quot;, the default value will be restored. <p>Note, that in some cases an empty value is useful. Use &quot;none&quot; in this case - it can be useful for colours and for formats.</p> </dd>
</dl> <dl> 
<dt><b>::Plotchart::plotstyle</b> <i>subcmd</i> <i>style</i> <i>args</i></dt> 
<dd>Manipulate the <i>style</i> in which subsequent plots will be drawn. The default style is &quot;default&quot;, but you can define and load any number of other styles.</dd>
</dl> <dl> 
<dt>string <i>subcmd</i> (in)</dt> 
<dd>The subcommand to be executed:</dd>
</dl> <ul> <li><i>configure</i> - this subcommand allows you to set the options per chart type. It takes the same options as the <b>plotconfig</b> command.</li> <li><i>current</i> - return the current style</li> <li><i>load</i> - make the given style the active style for subsequent plots and charts</li> <li><i>names</i> - return the list of currently defined styles</li>
</ul> <dl> 
<dt>string <i>style</i> (in)</dt> 
<dd>The name of the plot style to manipulate</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>The new options for the style. Each option is described by: chart type, component of the chart, property of the component and the new value for the property - see the <b>plotconfig</b> command for details.</dd>
</dl> <p>Below is a detailed list of the components and properties:</p>
<dl> 
<dt>•</dt> 
<dd>Axes come in a wide variety:</dd>
</dl> <ul> <li>leftaxis, rightaxis, topaxis, bottomaxis for the plots with a rectangular shape.</li> <li>xaxis, yaxis and zaxis are used for the 3D plots</li> <li>axis, this represents the radial and tangential axes of a polar plot</li>
</ul> <dl> 
 
<dd>All axes have the following properties:</dd>
</dl> <ul> <li>color - the colour of the line and the tickmarks</li> <li>thickness - the width of the line of the axis itself, not the tickmarks</li> <li>ticklength - the length of the tickmarks in pixels. A positive value is outward, a negative value is inward.</li> <li>font - the font for the labels and the text at the axis</li> <li>format - the format for rendering the (numerical) labels. For the time axis it is the format for a date and time.</li> <li>textcolor - the colour for the labels and the text.</li> <li>labeloffset - space (in pixels) between the tickmark and the actual label</li> <li>minorticks - number of minor tickmarks between the major tickmarks</li> <li>shownumbers - show the numbers/labels or not.</li> <li>showaxle - show the axis line or not.</li>
</ul> <ul> <li>The <i>margin</i> is important for the layout. Currently only the rectangular plots allow the margins to be set: left, right, top and bottom. The values are in pixels.</li> <li>The <i>text</i> component is meant for any text appearing via the plaintext subcommand. The properties are: textcolor, font and anchor (positioning of the text relative to the given coordinates).</li> <li>The <i>background</i> has two properties: outercolor, the colour outside of the actual plot, and innercolor, the colour inside the plot. (Note: only &quot;outercolor&quot; has now been implemented).</li> <li>The <i>mask</i> has one property only: draw. If set to 1, the default, white rectangles are drawn to mimick the effects of clipping - excess data are made invisible this way. Otherwise these rectangles are not drawn. This is useful to control the layout more tightly, for instance with multiple plots in one canvas.</li> <li>The <i>title</i> component has the same properties as the <i>text</i> component (but it is independent of that component). It also has a <i>background</i> property: If not set (or set to the empty string) this is the same as the outercolor property of the <i>background</i> component, otherwise it is a separate colour.</li> <li>The <i>legend</i> has three properties: background, border and position. See the legend subcommand for the meaning.</li> <li>The <i>bar</i> components is used for all barchart-like plots and has three properties: <i>barwidth</i> (relative width of the bars in relation to the items along the axis), <i>innermargin</i> (the relative width of the gaps between bars or groups of bars) and the <i>outline</i> colour.</li> <li>The <i>labels</i> component is used to describe the appearance of the labels of piecharts and &quot;spiral&quot; piecharts. The properties are:</li>
</ul> <ul> <li>textcolor - colour of the label text</li> <li>font - font to be used for the label text</li> <li>placement - <i>out</i> of the circle or <i>in</i> the circle</li> <li>sorted - the data are sorted in ascending order first</li> <li>shownumbers - the labels are combined with the numbers according to the format</li> <li>format - the format to be used (defaults to: &quot;%s (%g)&quot;) if the numbers are to shown. The format command gets the label first, then the number)</li> <li>formatright - if given, the format to be used for labels and numbers appearing to the right of the pie. The format command gets the number first, then the label. (Defaults to &quot;&quot;)</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The <i>slice</i> component has properties to control the appearance of the sections in the pie diagram:</dd>
</dl> <ul> <li>outline - the colour of the line around the slices (default: black)</li> <li>outlinewidth - width of the line around the slices (default: 1 pixel)</li> <li>startangle - the angle w.r.t. positive x-axis where the first slice starts</li> <li>direction - the direction in which to draw the slices (default: +, that is clockwise)</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The table charts use the general components <i>title</i> and <i>margin</i> and further more the specific components <i>header</i>, <i>oddrow</i>, <i>evenrow</i>, <i>cell</i> and <i>frame</i>:</dd>
</dl> <ul> <li><i>header</i>, <i>oddrow</i> and <i>evenrow</i> have the properties: <i>background</i>, <i>font</i>, <i>color</i>, <i>height</i> and <i>anchor</i> with obvious meanings.</li> <li>The <i>cell</i> component defines in addition <i>leftspace</i>, <i>rightspace</i> and <i>topspace</i> for fine-grained control of the spacing inside the cell. These are not set via the <i>cellconfigure</i> subcommand however.</li> <li>Finally the <i>frame</i> component uses <i>color</i>, <i>outerwidth</i> (for the width of the line surrounding the whole table) and <i>innerwidth</i> (for the width of lines separating columns and rows).</li>
</ul> <dl> 
<dt>•</dt> 
<dd>The target diagram and the Taylor diagram use the <i>limits</i> components in addition to the various general components. The limits component has one property: the color of the circles and circle segments. <p>For the Taylor diagram you can specify the color of the reference circles via the <i>reference</i> component.</p> </dd>
</dl>
<dl> 
<dt><b>::Plotchart::eraseplot</b> <i>anyplot</i></dt> 
<dd>Erase the plot/chart with all resources connected to it.</dd>
</dl> <dl> 
<dt>string <i>anyplot</i> (in)</dt> 
<dd>The plot/chart command. All canvas items associated with this command and all internal resources will be removed, including the plot/chart command itself.</dd>
</dl> <p>See the examples in plotdemos7.tcl for its use.</p> <h2>SCROLLING FOR TIMECHARTS AND GANTT CHARTS</h2>
<p>For two types of plots automatic scrolling management has been implemented: timecharts and Gantt charts. The subcommands <i>hscroll</i> and <i>vscroll</i> associate (existing) scrollbars to the plot, in much the same way as for text and canvas widgets.</p>
<p>Once the association is made, the scrollbars are automatically updated if:</p>
<ul> <li>You add an item with a period wider than the current one.</li> <li>You add a vertical line for a time beyond the current bounds.</li> <li>You add an extra item beyond the number that was used to create the chart.</li>
</ul>
<p>For instance:</p> <pre>package require Plotchart
canvas .c -width 400 -height 200
scrollbar .y -orient vertical
scrollbar .x -orient horizontal
grid .c .y -sticky news
grid .x    -sticky news
source plotchart.tcl
set s [::Plotchart::createTimechart .c &quot;1 january 2004&quot;  &quot;31 december 2004&quot; 4]
$s period &quot;Spring&quot; &quot;1 march 2004&quot; &quot;1 june 2004&quot; green
$s period &quot;Summer&quot; &quot;1 june 2004&quot; &quot;1 september 2004&quot; yellow
$s vertline &quot;1 jan&quot; &quot;1 january 2004&quot;
$s vertline &quot;1 apr&quot; &quot;1 april 2004&quot;
$s vertline &quot;1 jul&quot; &quot;1 july 2004&quot;
$s vertline &quot;1 oct&quot; &quot;1 october 2004&quot;
$s vertline &quot;1 jan&quot; &quot;1 january 2005&quot;
$s vertline &quot;1 apr&quot; &quot;1 april 2005&quot;
$s vertline &quot;1 jul&quot; &quot;1 july 2005&quot;
$s milestone &quot;Longest day&quot; &quot;21 july 2004&quot;
$s milestone &quot;Longest day 2&quot; &quot;21 july 2004&quot;
$s milestone &quot;Longest day 3&quot; &quot;21 july 2004&quot;
$s milestone &quot;Longest day 4&quot; &quot;21 july 2004&quot;
$s milestone &quot;Longest day 5&quot; &quot;21 july 2004&quot;
$s milestone &quot;Longest day 6&quot; &quot;21 july 2004&quot;
$s title &quot;Seasons (northern hemisphere)&quot;
$s vscroll .y
$s hscroll .x
</pre><p>The original extent of the chart is from 1 january 2004 to 31 december 2004. But because of the addition of vertical lines in 2005 and more items than was specified at the creation of the chart, both the horizontal and the vertical scrollbar will be enabled.</p><h2>SPECIALISED PLOTS</h2>
<p>Most of the plot and chart types described above have a fairly general use and you simply prepares the data to be plotted yourself. This section describes several plot types that are more specialised, in the sense that they have specific purposes and you pass raw data that are then processed in the plotting routines.</p>
<p>Currently there are the following types:</p>
<dl> 
<dt>•</dt> 
<dd>Target diagrams are used to assess the capacity of numerical models to reproduce measurement data. They are described in detail in:</dd>
</dl> <pre>Jason K. Joliff et al.
    Summary diagrams for coupled hydrodynamic-ecosystem model skill assessment
    Journal of Marine Systems 76 (2009) 64-82
    DOI: 10.1016/j.jmarsys.2008.05.014
</pre> <dl> 
<dt>•</dt> 
<dd>Performance profiles are used for comparing the performance of numerical methods or implementations thereof with each other. For more information:</dd>
</dl> <pre>Desmond Higham and Nicholas Higham
    Matlab Guide
    SIAM, 2005, Philadephia
</pre> <dl> 
<dt>•</dt> 
<dd>Taylor diagrams are another graphical representation of how numerical models reproduce measurement data. A detailed description appears in <i>https://en.wikipedia.org/wiki/Taylor_diagram</i></dd>
</dl>
<p>Most of the general methods for XY-plots work for these plots as well, but their creation and the methods to plot the data are very specific.</p>
<dl> 
<dt><b>::Plotchart::createTargetDiagram</b> <i>w</i> <i>limits</i> <i>scale</i></dt> 
<dd>Create a new target diagram with circles indicating specific limits. The x-axis represents the unbiased &quot;root-mean-square difference&quot; (typically varying between -1 and 1) and the y-axis represents the normalised bias. <p>Data points closer to the origin represent better results than data points further away.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>limits</i> (in)</dt> 
<dd>List of radii for the circles that represent the limits (for instance: 0.5 and 0.7)</dd> 
<dt>double <i>scale</i> (in)</dt> 
<dd>Scale for the axes - defaults to 1, but if the model results are a poor fit, then that may be too small a value. Both axes are scaled in the same way.</dd>
</dl> 
<dl> 
<dt><b>$target</b> plot <i>series</i> <i>xvalues</i> <i>yvalues</i></dt> 
<dd>The plot method takes two series of data of the same length, the first one representing the model results, the second one represent the measurements or, more general, the data that need to be reproduced.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series (it will be plotted as a symbol that is configured via the <i>$target dataconfig</i> command (see the XY-plot equivalent for an explanation)</dd> 
<dt>list <i>xvalues</i> (in)</dt> 
<dd>List of model results (missing values are represented as empty strings)</dd> 
<dt>list <i>yvalues</i> (in)</dt> 
<dd>List of measured values (missing values are represented as empty strings; only if both the x and the y values are given, is the pair used in the computations)</dd>
</dl> <dl> 
<dt><b>::Plotchart::createPerformanceProfile</b> <i>w</i> <i>max</i></dt> 
<dd>Create a diagram to show the performance of various numerical methods (or solvers). The idea is to first run these methods on a set of problems and measure their performance. The smaller the number the better. Then these methods are compared via a so-called performance profile: the data are scaled and ordered, such that the best method ends up highest. <p>Because of the nature of the plot all data must be given at once.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>float <i>max</i> (in)</dt> 
<dd>Maximum value for the x-axis (the x-axis is the scaled performance of the series).</dd>
</dl> <dl> 
<dt><b>$performance</b> plot <i>series_and_data_pairs</i></dt> 
<dd>Plot the data for each given method. The data are identified by the series name and the appearance is controlled via prior dataconfig subcommand.</dd>
</dl> <dl> 
<dt>list <i>series_and_data_pairs</i> (in)</dt> 
<dd>List of series names and data. All data must be given at once.</dd>
</dl> <dl> 
<dt><b>::Plotchart::createTaylorDiagram</b> <i>w</i> <i>radius_data</i> <i>args</i></dt> 
<dd>Create a new Taylor diagram (one quadrant) with circles indicating the distance to the reference point. <p>The data points are given as the standard deviation and the correlation to the reference.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the plot.</dd> 
<dt>list <i>radius_data</i> (in)</dt> 
<dd>A list of the maximum radius for the standard deviation and the step size. Quarter circles are drawn with the axis labels.</dd>
</dl> <p>Currently one option is supported:</p> <dl> 
<dt><b>reference</b> value</dt> 
<dd>Reference value for the data points to be compared with. It appears as a dot at the x-axis. Along with this dot circle segments are drawn at the same spacing as the axis labels to indicate the distance of the data points from the reference.</dd>
</dl> <dl> 
<dt><b>$taylor</b> plot <i>series</i> <i>stdev</i> <i>corr</i></dt> 
<dd>The plot method takes the standard deviation and the correlation to the reference as input and draws a symbol as a representation. The standard deviation serves as the distance from the origin and the correlation determines the angle.</dd>
</dl> <dl> 
<dt>string <i>series</i> (in)</dt> 
<dd>Name of the series (it will be plotted as a symbol that is configured via the <i>$target dataconfig</i> command (see the XY-plot equivalent for an explanation)</dd> 
<dt>float <i>stdev</i> (in)</dt> 
<dd>Standard deviation of the data point</dd> 
<dt>list <i>corr</i> (in)</dt> 
<dd>Correlation coefficient with the reference dataset</dd>
</dl> <dl> 
<dt><b>::Plotchart::createHeatmap</b> <i>w</i> <i>rowlabels</i> <i>columnlabels</i> <i>args</i></dt> 
<dd>Create a heatmap, i.e. a tableau of rectangles whose colours depend on some data. The row and column labels are used as identifiers when filling in the data. The number of them determines the size of the tableau. <p>The data are passed by row, by column or per individual cell.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the heatmap.</dd> 
<dt>list <i>rowlabels</i> (in)</dt> 
<dd>List of labels to display at each row. The labels also serve as identifiers.</dd> 
<dt>list <i>columnlabels</i> (in)</dt> 
<dd>List of labels to display at each column. The labels also serve as identifiers.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more arguments to influence the size of the heatmap. See XY plot for more information.</dd>
</dl> <dl> 
<dt><b>$heatmap</b> plot row <i>label</i> <i>data</i></dt> 
<dd>Use the given data to fill the rectangles belonging to the row &quot;label&quot;.</dd>
</dl> <dl> 
<dt>string <i>label</i> (in)</dt> 
<dd>String indicating which row to use.</dd> 
<dt>list <i>data</i> (in)</dt> 
<dd>List of numerical data to be used for the colouring of the rectangles.</dd>
</dl> <dl> 
<dt><b>$heatmap</b> plot column <i>label</i> <i>data</i></dt> 
<dd>Use the given data to fill the rectangles belonging to the column &quot;label&quot;.</dd>
</dl> <dl> 
<dt>string <i>label</i> (in)</dt> 
<dd>String indicating which column to use.</dd> 
<dt>list <i>data</i> (in)</dt> 
<dd>List of numerical data to be used for the colouring of the rectangles.</dd>
</dl> <dl> 
<dt><b>$heatmap</b> plot cell <i>rowlabel</i> <i>columnlabel</i> <i>value</i></dt> 
<dd>Use the given value to fill the rectangle belonging to the cell with the given row and column labels.</dd>
</dl> <dl> 
<dt>string <i>rowlabel</i> (in)</dt> 
<dd>String indicating which row to use.</dd> 
<dt>string <i>columnlabel</i> (in)</dt> 
<dd>String indicating which column to use.</dd> 
<dt>float <i>value</i> (in)</dt> 
<dd>Value to be used for the colouring of the cell.</dd>
</dl> <dl> 
<dt><b>$heatmap</b> scale values <i>min</i> <i>max</i></dt> 
<dd>Set the range for the values - they are mapped to a colour via linear interpolation.</dd>
</dl> <dl> 
<dt>float <i>min</i> (in)</dt> 
<dd>Minimum value to be used.</dd> 
<dt>float <i>max</i> (in)</dt> 
<dd>Maximum value to be used.</dd>
</dl> <dl> 
<dt><b>$heatmap</b> scale colours <i>mincolour</i> <i>maxcolour</i></dt> 
<dd>Set the colours to be used for the minimum and the maximum values. The actual colour is determined via linear interpolation of the RGB values.</dd>
</dl> <dl> 
<dt>string <i>mincolour</i> (in)</dt> 
<dd>Colour to be used at the minimum value.</dd> 
<dt>string <i>maxcolour</i> (in)</dt> 
<dd>Colour to be used at the maximum value.</dd>
</dl> <dl> 
<dt><b>::Plotchart::createCircleplot</b> <i>w</i> <i>labels</i> <i>args</i></dt> 
<dd>Create a circle plot, i.e. a circle with labels that can be connected by coloured arcs. Typical use: present the relationship between the items on the circle in a graphical way. <p>The connections can be drawn pair by pair.</p> </dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>Name of the <i>existing</i> canvas widget to hold the circle plot.</dd> 
<dt>list <i>rowlabels</i> (in)</dt> 
<dd>List of labels to display along the circle. Each label is accompanied by a filled dot.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>Zero or more arguments to influence the size of the circle plot. See XY plot for more information.</dd>
</dl> <dl> 
<dt><b>$circleplot</b> connect <i>label1</i> <i>label2</i> <i>colour</i> <i>width</i></dt> 
<dd>Connect the two labels via a coloured arc of given width (the arc is actually a parabola).</dd>
</dl> <dl> 
<dt>string <i>label1</i> (in)</dt> 
<dd>String indicating the first label to connect.</dd> 
<dt>string <i>label2</i> (in)</dt> 
<dd>String indicating the second label to connect.</dd> 
<dt>string <i>colour</i> (in)</dt> 
<dd>Colour to use for the connected arc.</dd> 
<dt>string <i>width</i> (in)</dt> 
<dd>Width for the connected arc.</dd>
</dl> <dl> 
<dt><b>$circleplot</b> modify <i>label</i> <i>args</i></dt> 
<dd>Modify the appearance of the label and the accompanying dot.</dd>
</dl> <dl> 
<dt>string <i>label</i> (in)</dt> 
<dd>String indicating which label to modify.</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>List of key-value pairs:</dd>
</dl> <ul> <li><i>-textcolour colour</i> - colour of the text to be used (alternative: &quot;-textcolor&quot;)</li> <li><i>-font font</i> - font for the text</li> <li><i>-dotcolour colour</i> - colour for the dot (alternative: &quot;-dotcolor&quot;)</li>
</ul> <h2>ADDING SPECIFIC PLOT METHODS</h2>
<p>The command <i>plotmethod</i> can be used to add new methods for a particular plot or chart type. It is intended to help you develop specialised graphical displays.</p>
<dl> 
<dt><b>::Plotchart::plotmethod</b> <i>charttype</i> <i>methodname</i> <i>plotproc</i></dt> 
<dd>Adds a new method for the given plot or chart type. The method is implemented by the command or procedure given in the plotproc argument. The procedure will be called with two extra arguments, the name of the created plot and the canvas widget that contains (see the example below).</dd>
</dl> <dl> 
<dt>string <i>charttype</i> (in)</dt> 
<dd>The type of plot or chart that the new method should be added to.</dd> 
<dt>string <i>methodname</i> (in)</dt> 
<dd>Name of the method to be used.</dd> 
<dt>string <i>plotproc</i> (in)</dt> 
<dd>Name of the command or procedure that implements the method.</dd>
</dl> <p>Here is a trivial example of how to use this:</p> <pre>#
# The custom method &quot;doodle&quot; always adds the text &quot;DOODLE&quot;
# to the plot
#
proc doodle {p w x y} {
    $p plaintext $x $y &quot;DOODLE&quot;
}
::Plotchart::plotmethod xyplot doodle doodle
#
# Use it
pack [canvas .c]
set p [::Plotchart::createXYPlot .c {0 100 10} {0 20 5}]
$p doodle 40 10
</pre> <h2>TABLE CHARTS</h2>
<p>To show what you can do with table charts, here is a simple example that plots a number of random data. The colours depend on the range that the data belong to. For this the procedure <i>setColor</i> is used.</p> <pre>package require Plotchart
pack [canvas .c -bg white -height 300] -fill both -expand yes
::Plotchart::plotconfig table frame outerwidth 3
::Plotchart::plotconfig table frame color red
set t [::Plotchart::createTableChart .c {&quot;Column 1&quot; &quot;Column 2&quot; &quot;Column 3&quot;} 80]
proc setColor {table widget row col value} {
    $table cellconfigure -background white -color black
    if { $value &lt; 2.0 } {
        $table cellconfigure -background red -color white
    }
    if { $value &gt; 6.0 } {
        $table cellconfigure -background green
    }
    return [format &quot;%6.3f&quot; $value]
}
# Command must already exist ...
$t formatcommand setColor
$t title &quot;Demonstration of table charts&quot;
$t separator
for {set i 0} {$i &lt; 9} {incr i} {
    set row {}
    for {set j 0} {$j &lt; 3} {incr j} {
        lappend row [expr {10.0 * rand()}]
    }
    if { $i == 3 } {
        $t separator
    }
    $t row $row
}</pre> <h2>CONTROL DISPLAYS</h2>
<p>TODO</p> <h2>USING DATE/TIME LABELS</h2>
<p>The options -timeformat and -gmt are used to control the display of date/time labels along the x-axis for those plot types for which it makes sense. These options were implemented to take care of date/time labels for stripcharts, as you can also use custom labels (the option -xlabels) if the axis is &quot;static&quot;. Since this is not the case for stripcharts, this was not an option (Tcllib/Tklib bug 3613718). You can also specify the -locale option to get a localised date/time label. The example below illustrates how to use the -timeformat option. The -gmt option merely suppresses the handling of daylight saving time by the [clock format] command.</p> <pre>package require Plotchart
pack [canvas .c -width 500 -bg white]
#
# Note that we need to present the x values as clock seconds
#
set start [clock scan  &quot;0:00&quot;]
set stop  [clock scan &quot;10:00&quot;]
set s [Plotchart::createStripchart .c [list $start $stop 7200] {0 10 1} -timeformat &quot;%H:%M&quot;]
# With a locale like &quot;de&quot;:
#set s [Plotchart::createStripchart .c [list $start $stop 7200] {0 10 1} -timeformat &quot;%H:%M&quot; -locale de]
foreach {x y} {0 0 2 5 5 2 9 9 12 10} {
    set x [expr {$start + 3600 * $x}] ;# Convert hour to clock seconds
    $s plot a $x $y
}</pre><p>The <i>plot</i> subcommand simply interprets the x and y data as straightforward numbers, so that you need to do the conversion from date/time to &quot;clock seconds&quot; yourself.</p><h2>ARRANGING MULTIPLE PLOTS IN A CANVAS</h2>
<p>The command <i>plotpack</i> allows you to copy the contents of a plot into another canvas widget. This canvas widget does not act as a composite plot, but it can be saved as a PostScript file for instance: Note: the command simply takes a snapshot of the plots/charts as they are at that moment.</p>
<dl> 
<dt><b>::Plotchart::plotpack</b> <i>w</i> <i>dir</i> <i>args</i></dt> 
<dd>Copy the contents of the plots/charts into another widget, in a manner similar to the <i>pack</i> geometry manager.</dd>
</dl> <dl> 
<dt>widget <i>w</i> (in)</dt> 
<dd>The name of the canvas widget to copy the plots/charts into</dd> 
<dt>string <i>dir</i> (in)</dt> 
<dd>The direction of the arrangement - top, left, bottom or right</dd> 
<dt>list <i>args</i> (in)</dt> 
<dd>List of plots/charts to be copied.</dd>
</dl> <p>For example:</p> <pre>    set p1 [createXYPlot ...]
    set p2 [createBarchart ...]
    ... fill the plots ...
    toplevel .t
    pack [canvas .t.c2 -width ...]
    #
    # Copy the two plots above each other in the new canvas
    #
    plotpack .t.c2 top $p1 $p2
</pre><p>A different method is to use the <i>-box</i> and <i>-axesbox</i> options when creating the plot. These control the area in the canvas where the plot or chart will be drawn.</p><p>The <i>-box</i> option takes as its value a list of four numbers:</p>
<ul> <li>X-coordinate of the upper-left corner of the area that will contain the plot or chart (simply a canvas coordinate)</li> <li>Y-coordinate of the upper-left corner</li> <li>Width of the area</li> <li>Height of the area</li>
</ul>
<p>Specifying the width and height makes it easier to reposition the area with respect to other plots.</p>
<p>The <i>-axesbox</i> option is meant to make aligning the axes of a plot with those of other plots easier. The option takes a list of six arguments:</p>
<ul> <li>Identification of the plot with respect to which it should be positioned (the command returned by the creation command).</li> <li>The anchor position that should be used (n, nw, ...)</li> <li>X-coordinate of the upper-left corner of the area that will contain the plot or chart. This coordinates is taken relative to the <i>anchor position</i></li> <li>Y-coordinate of the upper-left corner</li> <li>Width of the axis area</li> <li>Height of the axis area</li>
</ul>
<p>With this option the area the axes occupy is first determined and the complete area is derived from the margins.</p>
<p>For example:</p> <pre>    set p2 [::Plotchart::createXYPlot .c {0 10 1} {-5 5 2.5} -axesbox [list $p1 ne 0 0 200 200]]
</pre><p>will create a second plot whose left axis coincides with the right axis of plot &quot;\$p1&quot; and the top of the axis is at the same heigt as well - because the axes are positioned at a point 0 pixels to the left and 0 pixels below the north-east corner.</p><h2>INTERACTIVE USE</h2>
<p><i>Plotchart</i> has several features for interactive use (cf. <b>NOTES ON TAGS</b>):</p>
<ul> <li>The legend can be moved around by pressing mouse button 1 in the legend's box and keeping it down.</li> <li>You can use the <i>bindplot</i> and <i>bindlast</i> commands to define actions that are to be taken when the user clicks on an element of the plot or chart. (see below, see also the sample code in plotdemos12.tcl)</li> <li><i>Piecharts</i> can show an &quot;exploded&quot; segment that you can select with mouse button 1.</li>
</ul>
<p>If you require different forms of interaction, not covered by <i>Plotchart</i> itself, you can use the tags on the various canvas elements to define other bindings.</p>
<p>The <i>bindplot</i> and <i>bindlast</i> are defined as follows:</p>
<dl> 
<dt><b>$anyplot</b> bindplot <i>event</i> <i>command</i> <i>args</i></dt> 
<dd>Register a command that will be run whenever the given event occurs in the plot.</dd>
</dl> <dl> 
<dt>string <i>event</i></dt> 
<dd>The event that you want to bind the command to</dd> 
<dt>string <i>command</i></dt> 
<dd>Name of the command/procedure that you want to run. The following arguments are prefixed: the x- and y-coordinates of the point in the plot (the world coordinates!), so that the procedure has the signature:</dd>
</dl> <pre>    cmd $xworld $yworld $string1 $string2 $string3
</pre> <dl> 
 
<dd>assuming the argument &quot;command&quot; is: {cmd A B C}</dd>
</dl> <dl> 
<dt><b>$anyplot</b> bindlast <i>series</i> <i>event</i> <i>command</i></dt> 
<dd>Register a command that will be run when the event occurs within the neighbourhood of the last point added to the given series. (You can use directly after inserting a data point. All such commands will remain active).</dd>
</dl> <dl> 
<dt>string <i>event</i></dt> 
<dd>The event that you want to bind the command to</dd> 
<dt>list <i>command</i></dt> 
<dd>Name of the command/procedure that you want to run. The following arguments are prefixed: the x- and y-coordinates of the point in the plot (the world coordinates!), so that the procedure has the signature:</dd>
</dl> <pre>    cmd $xworld $yworld $string1 $string2 $string3
</pre> <dl> 
 
<dd>assuming the argument &quot;command&quot; is: {cmd A B C}</dd>
</dl> <p>Here is an example - show the values of the data points in an annotation (from the sample code in plotdemos12.tcl):</p> <pre>#
# Procedure for showing an annotation
#
proc showAnnotation {xcoord ycoord plot w} {
    $plot balloon $xcoord $ycoord &quot;Data point: [format &quot;%.3f, %.3f&quot; $xcoord $ycoord]&quot; north
    after 2000 [list removeAnnotation $w]
}
#
# Procedure for erase an annotation
#
proc removeAnnotation {w} {
    # Use the tags to remove all annotations
    $w delete BalloonText
    $w delete BalloonFrame
}
#
# Create a simple plot and a label
#
pack [canvas .c -bg white] [label .l -textvariable coords]
set p [::Plotchart::createXYPlot .c {0 1000 200} {0 10 1}]
$p dataconfig series1 -type both -symbol cross
foreach x {1 2 5 10 20 50 100 200 500 1000} {
    $p plot series1 $x [expr {log($x)}]
    #
    # Show the annotation for each data point
    #
    $p bindlast series1 &lt;Enter&gt; [list showAnnotation $p %W]
}
</pre> <h2>NOTES ON TAGS</h2>
<p>The implementation of <i>Plotchart</i> relies heavily on the canvas's ability to identify graphical objects by tags and to change the drawing order of the objects. This section documents the tags that are used.</p>
<p>(<i>Note:</i> the tags are not always used consistently - see the notes appearing with the various tags. This section describes the current state.)</p>
<p><i>General graphical objects:</i></p>
<ul> <li><i>mask</i> - Used to manipulate the opaque rectangles that ensure data outside the viewport are not shown.</li> <li><i>topmask, horizmask, vertmask</i> - specialised tags, used for scrollable plots.</li> <li><i>title</i> - Used for title strings.</li> <li><i>BalloonText, BalloonFrame</i> - Used to manipulate balloon text.</li> <li><i>PlainText</i> - Used to manipulate ordinary text without any decoration.</li> <li><i>background</i> - Tag used for gradient and image backgrounds (and for gradient-filled bars).</li> <li><i>xaxis, yaxis</i> - Tags used for all objects related to horizontal or vertical axes. (also: both for numerical axes and axes with labels as in barcharts). Note, however, that the <i>text</i> along the axes has no particular tag.</li> <li><i>raxis</i> - Tag used for all objects related to a <i>right</i> axis.</li> <li><i>taxis</i> - Tag used for all objects related to a <i>time</i> axis.</li> <li><i>axis3d</i> - Tag used for 3D axes</li> <li><i>xtickline, ytickline</i> - Tags used for ticklines.</li> <li><i>legend, legengb, legendobj</i> - Tags used for the legend. The latter is used to manipulate the legend as a whole.</li> <li><i>legend_series</i> - Tag used to control the appearance of the legend entry (&quot;series&quot; should be replaced by the series name).</li> <li><i>object</i> - used as standard tag for all objects drawn with the <b>::Plotchart::drawobject</b> procedure. Tags given at object creation time are added to this tag.</li>
</ul>
<p><i>XY-plots (all types of axes):</i></p>
<dl> 
<dt>•</dt> 
<dd><i>data</i> - The general tag to identify graphical objects associated with data. <i>data_seriesname</i> - The tag specific to a data series (&quot;seriesname&quot; should be replaced). <i>band</i> - The horizontal or vertical band drawn with the xband otr yband subcommands have this tag by the actual name). <i>xtext</i> - The text labelling the xaxis. <i>ytext</i> - The text labelling hte yaxis horizontically. <i>vtext</i> - The text labelling the yaxis vertically.</dd>
</dl>
<p>Items such as labelled dots only have the &quot;data&quot; tag.</p>
<p><i>Piecharts and spiral pies:</i></p>
<dl> 
<dt>•</dt> 
<dd><i>segment_segmentnumber</i> - The tag identifying the segment, the string &quot;segmentnumber&quot; should be replaced by the actual number. This tag is used to explode the segments.</dd>
</dl>
<p><i>Barcharts:</i></p>
<p>Barcharts use the same tags as xy-plots (but for gradient-filled bars the data_seriesname is not used).</p>
<p><i>Histograms and isometric plots:</i></p>
<p>Currently the only tag used is &quot;data&quot;.</p>
<p><i>Time-charts:</i></p>
<p>As these plots are scrollable, several tags are used specific to the scrolling: vertscroll, horizscroll, below, lowest, above, timeline, tline. Each item also has a tag of the form &quot;item_number&quot;, where &quot;number&quot; is to be replaced by the actual sequence number of the item.</p>
<p><i>Gantt charts:</i></p>
<p>In addition to the tags described for the time-charts, the following tags are used: description, completed, summary and summarybar.</p>
<p><i>Radial charts and polar plots:</i></p>
<p>Currently the radial lines indicating the grid have no tags. The graphical objects associated with data only have the &quot;data&quot; tag.</p>
<p><i>Windroses:</i></p>
<p>Only the tag <i>data_number</i> is currently used (&quot;number&quot; should be replaced by the sequence number of the data, starting at 0.</p>
<p><i>Contour and isoline plots:</i></p>
<p>No tags are used.</p>
<p><i>3D plots and 3D ribbon plots:</i></p>
<p>Tags are used for the axes and for the data objects:</p>
<dl> 
<dt>•</dt> 
<dd><i>data</i> - The general tag to identify graphical objects associated with data. <i>line</i> - The tag used for lines created with the plotline subcommand.</dd>
</dl>
<p><i>Charts decorated with 3D effects:</i></p>
<p>The following tags are used to identify various types of graphical objects: platform, background, d, u, ticklines.</p>
<p>The text associated with the bars has no tags. The ribbon lines and areas have no tags either.</p>
<p><i>Tables:</i></p>
<p>Tags used are: frame, cellbg and celltext</p>
<p><i>Special plot types (target diagrams, Taylor diagrams:</i></p>
<p>Tags used are: limits, limit_labels, reference <i>In addition:</i> To implement multiple plots and charts in a single canvas, all items also get as a tag the plot/chart they belong to. This enables Plotchart to manipulate only those items.</p> <h2>TODO - SOME PRIVATE NOTES</h2>
<p>I have the following wishlist:</p>
<ul> <li>Isometric plots - allow new items to be implemented easily.</li> <li>A general 3D viewer - emphasis on geometry, not a ray-tracer.</li> <li>Several improvements for boxplots:</li>
</ul> <ul> <li>Height of the box scales with the logarithm of the number of points</li> <li>Marker line to indicate a &quot;current&quot; value</li> <li>Box drawn from quantiles</li>
</ul> <p>&lt;</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>plotchart</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation. &lt;</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2022 Arjen Markus &lt;arjenmarkus@users.sourceforge.net&gt;
</pre>

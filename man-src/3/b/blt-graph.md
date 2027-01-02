---
title: "blt::graph(3)"
name: "blt-graph"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-graph/"
description: "graph – 2D graph for plotting X-Y coordinate data."
---

<p>graph – 2D graph for plotting X-Y coordinate data.</p> <h2>SYNOPSIS</h2>
<p>graph pathName ?option value?...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>graph</b> command creates a graph for plotting two-dimensional data (X-Y coordinates). It has many configurable components: coordinate axes, elements, legend, grid lines, cross hairs, etc. They allow you to customize the look and feel of the graph.</p> <h2>INTRODUCTION</h2>
<p>The <b>graph</b> command creates a new window for plotting two-dimensional data (X-Y coordinates). Data points are plotted in a rectangular area displayed in the center of the new window. This is the <i>plotting area</i>. The coordinate axes are drawn in the margins around the plotting area. By default, the legend is displayed in the right margin. The title is displayed in top margin.</p>
<p>The <b>graph</b> widget is composed of several components: coordinate axes, data elements, legend, grid, cross hairs, pens, postscript, and annotation markers.</p>
<dl> 
<dt><b>axis</b></dt> 
<dd>The graph has four standard axes (<b>x</b>, <b>x2</b>, <b>y</b>, and <b>y2</b>), but you can create and display any number of axes. Axes control what region of data is displayed and how the data is scaled. Each axis consists of the axis line, title, major and minor ticks, and tick labels. Tick labels display the value at each major tick.</dd> 
<dt><b>crosshairs</b></dt> 
<dd>Cross hairs are used to position the mouse pointer relative to the X and Y coordinate axes. Two perpendicular lines, intersecting at the current location of the mouse, extend across the plotting area to the coordinate axes.</dd> 
<dt><b>element</b></dt> 
<dd>An element represents a set of data points. Elements can be plotted with a symbol at each data point and lines connecting the points. The appearance of the element, such as its symbol, line width, and color is configurable.</dd> 
<dt><b>grid</b></dt> 
<dd>Extends the major and minor ticks of the X-axis and/or Y-axis across the plotting area.</dd> 
<dt><b>legend</b></dt> 
<dd>The legend displays the name and symbol of each data element. The legend can be drawn in any margin or in the plotting area.</dd> 
<dt><b>marker</b></dt> 
<dd>Markers are used annotate or highlight areas of the graph. For example, you could use a polygon marker to fill an area under a curve, or a text marker to label a particular data point. Markers come in various forms: text strings, bitmaps, connected line segments, images, polygons, or embedded widgets.</dd> 
<dt><b>pen</b></dt> 
<dd>Pens define attributes (both symbol and line style) for elements. Data elements use pens to specify how they should be drawn. A data element may use many pens at once. Here, the particular pen used for a data point is determined from each element's weight vector (see the element's <b>-weight</b> and <b>-style</b> options).</dd> 
<dt><b>postscript</b></dt> 
<dd>The widget can generate encapsulated PostScript output. This component has several options to configure how the PostScript is generated.</dd>
</dl> <h2>SYNTAX</h2> <pre><b>graph </b><i>pathName </i>?<i>option value</i>?...</pre> <p>The <b>graph</b> command creates a new window <i>pathName</i> and makes it into a <b>graph</b> widget. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist. Additional options may be specified on the command line or in the option database to configure aspects of the graph such as its colors and font. See the <b>configure</b> operation below for the exact details about what <i>option</i> and <i>value</i> pairs are valid.</p>
<p>If successful, <b>graph</b> returns the path name of the widget. It also creates a new Tcl command by the same name. You can use this command to invoke various operations that query or modify the graph. The general form is:</p> <pre><i>pathName </i><i>operation</i> ?<i>arg</i>?...</pre> <p>Both <i>operation</i> and its arguments determine the exact behavior of the command. The operations available for the graph are described in the <small><b>GRAPH OPERATIONS</b></small> section.</p>
<p>The command can also be used to access components of the graph.</p> <pre><i>pathName component operation</i> ?<i>arg</i>?...</pre> <p>The operation, now located after the name of the component, is the function to be performed on that component. Each component has its own set of operations that manipulate that component. They will be described below in their own sections.</p> <h2>EXAMPLE</h2>
<p>The <b>graph</b> command creates a new graph.</p> <pre>
# Create a new graph.  Plotting area is black.
graph .g -plotbackground black</pre> <p>A new Tcl command <b>.g</b> is also created. This command can be used to query and modify the graph. For example, to change the title of the graph to &quot;My Plot&quot;, you use the new command and the graph's <b>configure</b> operation.</p> <pre>
# Change the title.
.g configure -title &quot;My Plot&quot;</pre> <p>A graph has several components. To access a particular component you use the component's name. For example, to add data elements, you use the new command and the <b>element</b> component.</p> <pre>
# Create a new element named &quot;line1&quot;
.g element create line1 \
	-xdata { 0.2 0.4 0.6 0.8 1.0 1.2 1.4 1.6 1.8 2.0 } \
	-ydata { 26.18 50.46 72.85 93.31 111.86 128.47 143.14 
		155.85 166.60 175.38 }</pre> <p>The element's X-Y coordinates are specified using lists of numbers. Alternately, BLT vectors could be used to hold the X-Y coordinates.</p> <pre>
# Create two vectors and add them to the graph.
vector xVec yVec
xVec set { 0.2 0.4 0.6 0.8 1.0 1.2 1.4 1.6 1.8 2.0 }
yVec set { 26.18 50.46 72.85 93.31 111.86 128.47 143.14 155.85 
	166.60 175.38 }
.g element create line1 -xdata xVec -ydata yVec</pre> <p>The advantage of using vectors is that when you modify one, the graph is automatically redrawn to reflect the new values.</p> <pre>
# Change the y coordinate of the first point.
set yVector(0) 25.18</pre> <p>An element named <b>e1</b> is now created in <b>.b</b>. It is automatically added to the display list of elements. You can use this list to control in what order elements are displayed. To query or reset the element display list, you use the element's <b>show</b> operation.</p> <pre>
# Get the current display list 
set elemList [.b element show]
# Remove the first element so it won't be displayed.
.b element show [lrange $elemList 0 end]</pre> <p>The element will be displayed by as many bars as there are data points (in this case there are ten). The bars will be drawn centered at the x-coordinate of the data point. All the bars will have the same attributes (colors, stipple, etc). The width of each bar is by default one unit. You can change this with using the <b>-barwidth</b> option.</p> <pre>
# Change the X-Y coordinates of the first point.
set xVec(0) 0.18
set yVec(0) 25.18</pre> <p>An element named <b>line1</b> is now created in <b>.g</b>. By default, the element's label in the legend will be also <b>line1</b>. You can change the label, or specify no legend entry, again using the element's <b>configure</b> operation.</p> <pre>
# Don't display &quot;line1&quot; in the legend.
.g element configure line1 -label &quot;&quot;</pre> <p>You can configure more than just the element's label. An element has many attributes such as symbol type and size, dashed or solid lines, colors, line width, etc.</p> <pre>
.g element configure line1 -symbol square -color red \
	-dashes { 2 4 2 } -linewidth 2 -pixels 2c</pre> <p>Four coordinate axes are automatically created: <b>x</b>, <b>x2</b>, <b>y</b>, and <b>y2</b>. And by default, elements are mapped onto the axes <b>x</b> and <b>y</b>. This can be changed with the <b>-mapx</b> and <b>-mapy</b> options.</p> <pre>
# Map &quot;line1&quot; on the alternate Y-axis &quot;y2&quot;.
.g element configure line1 -mapy y2</pre> <p>Axes can be configured in many ways too. For example, you change the scale of the Y-axis from linear to log using the <b>axis</b> component.</p> <pre>
# Y-axis is log scale.
.g axis configure y -logscale yes</pre> <p>One important way axes are used is to zoom in on a particular data region. Zooming is done by simply specifying new axis limits using the <b>-min</b> and <b>-max</b> configuration options.</p> <pre>
.g axis configure x -min 1.0 -max 1.5
.g axis configure y -min 12.0 -max 55.15</pre> <p>To zoom interactively, you link the <b>axis configure</b> operations with some user interaction (such as pressing the mouse button), using the <b>bind</b> command. To convert between screen and graph coordinates, use the <b>invtransform</b> operation.</p> <pre>
# Click the button to set a new minimum 
bind .g &lt;ButtonPress-1&gt; { 
    %W axis configure x -min [%W axis invtransform x %x]
    %W axis configure x -min [%W axis invtransform x %y]
}</pre> <p>By default, the limits of the axis are determined from data values. To reset back to the default limits, set the <b>-min</b> and <b>-max</b> options to the empty value.</p> <pre>
# Reset the axes to autoscale again.
.g axis configure x -min {} -max {}
.g axis configure y -min {} -max {}</pre> <p>By default, the legend is drawn in the right margin. You can change this or any legend configuration options using the <b>legend</b> component.</p> <pre>
# Configure the legend font, color, and relief
.g legend configure -position left -relief raised \
	-font fixed -fg blue</pre> <p>To prevent the legend from being displayed, turn on the <b>-hide</b> option.</p> <pre>
# Don't display the legend.
.g legend configure -hide yes</pre> <p>The <b>graph</b> widget has simple drawing procedures called markers. They can be used to highlight or annotate data in the graph. The types of markers available are bitmaps, images, polygons, lines, or windows. Markers can be used, for example, to mark or brush points. In this example, is a text marker that labels the data first point. Markers are created using the <b>marker</b> component.</p> <pre>
# Create a label for the first data point of &quot;line1&quot;.
.g marker create text -name first_marker -coords { 0.2 26.18 } \
	-text &quot;start&quot; -anchor se -xoffset -10 -yoffset -10</pre> <p>This creates a text marker named <b>first_marker</b>. It will display the text &quot;start&quot; near the coordinates of the first data point. The <b>-anchor</b>, <b>-xoffset</b>, and <b>-yoffset</b> options are used to display the marker above and to the left of the data point, so that the data point isn't covered by the marker. By default, markers are drawn last, on top of data. You can change this with the <b>-under</b> option.</p> <pre>
# Draw the label before elements are drawn.
.g marker configure first_marker -under yes</pre> <p>You can add cross hairs or grid lines using the <b>crosshairs</b> and <b>grid</b> components.</p> <pre>
# Display both cross hairs and grid lines.
.g crosshairs configure -hide no -color red
.g grid configure -hide no -dashes { 2 2 }
# Set up a binding to reposition the crosshairs.
bind .g &lt;Motion&gt; {
    .g crosshairs configure -position @%x,%y
}</pre> <p>The crosshairs are repositioned as the mouse pointer is moved in the graph. The pointer X-Y coordinates define the center of the crosshairs.</p>
<p>Finally, to get hardcopy of the graph, use the <b>postscript</b> component.</p> <pre>
# Print the graph into file &quot;file.ps&quot;
.g postscript output file.ps -maxpect yes -decorations no</pre> <p>This generates a file <b>file.ps</b> containing the encapsulated PostScript of the graph. The option <b>-maxpect</b> says to scale the plot to the size of the page. Turning off the <b>-decorations</b> option denotes that no borders or color backgrounds should be drawn (i.e. the background of the margins, legend, and plotting area will be white).</p> <h2>GRAPH OPERATIONS</h2>
<dl> 
<dt><i>pathName </i><b>axis </b><i>operation </i>?<i>arg</i>?...</dt> 
<dd>See the <small><b>AXIS COMPONENTS</b></small> section.</dd> 
<dt><i>pathName </i><b>bar </b><i>elemName </i>?<i>option value</i>?...</dt> 
<dd>Creates a new barchart element <i>elemName</i>. It's an error if an element <i>elemName</i> already exists. See the manual for <b>barchart</b> for details about what <i>option</i> and <i>value</i> pairs are valid.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may be any option described below for the <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>configure </b>?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options of the graph. If <i>option</i> isn't specified, a list describing the current options for <i>pathName</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the option <i>option</i> is set to <i>value</i>. The following options are valid.</dd>
</dl> <dl> 
<dt><b>-aspect </b><i>width/height</i></dt> 
<dd>Force a fixed aspect ratio of <i>width/height</i>, a floating point number.</dd> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the background color. This includes the margins and legend, but not the plotting area.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the outside edge of the widget. The <b>-relief</b> option determines if the border is to be drawn. The default is <b>2</b>.</dd> 
<dt><b>-bottommargin </b><i>pixels</i></dt> 
<dd>If non-zero, overrides the computed size of the margin extending below the X-coordinate axis. If <i>pixels</i> is <b>0</b>, the automatically computed size is used. The default is <b>0</b>.</dd> 
<dt><b>-bufferelements </b><i>boolean</i></dt> 
<dd>Indicates whether an internal pixmap to buffer the display of data elements should be used. If <i>boolean</i> is true, data elements are drawn to an internal pixmap. This option is especially useful when the graph is redrawn frequently while the remains data unchanged (for example, moving a marker across the plot). See the <small><b>SPEED TIPS</b></small> section. The default is <b>1</b>.</dd> 
<dt><b>-cursor </b><i>cursor</i></dt> 
<dd>Specifies the widget's cursor. The default cursor is <b>crosshair</b>.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd>Specifies the font of the graph title. The default is <b>*-Helvetica-Bold-R-Normal-*-18-180-*</b>.</dd> 
<dt><b>-halo </b><i>pixels</i></dt> 
<dd>Specifies a maximum distance to consider when searching for the closest data point (see the element's <b>closest</b> operation below). Data points further than <i>pixels</i> away are ignored. The default is <b>0.5i</b>.</dd> 
<dt><b>-height </b><i>pixels</i></dt> 
<dd>Specifies the requested height of widget. The default is <b>4i</b>.</dd> 
<dt><b>-invertxy </b><i>boolean</i></dt> 
<dd>Indicates whether the placement X-axis and Y-axis should be inverted. If <i>boolean</i> is true, the X and Y axes are swapped. The default is <b>0</b>.</dd> 
<dt><b>-justify </b><i>justify</i></dt> 
<dd>Specifies how the title should be justified. This matters only when the title contains more than one line of text. <i>Justify</i> must be <b>left</b>, <b>right</b>, or <b>center</b>. The default is <b>center</b>.</dd> 
<dt><b>-leftmargin </b><i>pixels</i></dt> 
<dd>If non-zero, overrides the computed size of the margin extending from the left edge of the window to the Y-coordinate axis. If <i>pixels</i> is <b>0</b>, the automatically computed size is used. The default is <b>0</b>.</dd> 
<dt><b>-plotbackground </b><i>color</i></dt> 
<dd>Specifies the background color of the plotting area. The default is <b>white</b>.</dd> 
<dt><b>-plotborderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the plotting area. The <b>-plotrelief</b> option determines if a border is drawn. The default is <b>2</b>.</dd> 
<dt><b>-plotpadx </b><i>pad</i></dt> 
<dd>Sets the amount of padding to be added to the left and right sides of the plotting area. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the left side of the plotting area entry is padded by the first distance and the right side by the second. If <i>pad</i> is just one distance, both the left and right sides are padded evenly. The default is <b>8</b>.</dd> 
<dt><b>-plotpady </b><i>pad</i></dt> 
<dd>Sets the amount of padding to be added to the top and bottom of the plotting area. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the top of the plotting area is padded by the first distance and the bottom by the second. If <i>pad</i> is just one distance, both the top and bottom are padded evenly. The default is <b>8</b>.</dd> 
<dt><b>-plotrelief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect for the plotting area. <i>Relief</i> specifies how the interior of the plotting area should appear relative to rest of the graph; for example, <b>raised</b> means the plot should appear to protrude from the graph, relative to the surface of the graph. The default is <b>sunken</b>.</dd> 
<dt><b>-relief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect for the graph widget. <i>Relief</i> specifies how the graph should appear relative to widget it is packed into; for example, <b>raised</b> means the graph should appear to protrude. The default is <b>flat</b>.</dd> 
<dt><b>-rightmargin </b><i>pixels</i></dt> 
<dd>If non-zero, overrides the computed size of the margin extending from the plotting area to the right edge of the window. By default, the legend is drawn in this margin. If <i>pixels</i> is <b>0</b>, the automatically computed size is used. The default is <b>0</b>.</dd> 
<dt><b>-takefocus</b> <i>focus</i></dt> 
<dd>Provides information used when moving the focus from window to window via keyboard traversal (e.g., Tab and Shift-Tab). If <i>focus</i> is <b>0</b>, this means that this window should be skipped entirely during keyboard traversal. <b>1</b> means that the this window should always receive the input focus. An empty value means that the traversal scripts make the decision whether to focus on the window. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-tile </b><i>image</i></dt> 
<dd>Specifies a tiled background for the widget. If <i>image</i> isn't <b>&quot;&quot;</b>, the background is tiled using <i>image</i>. Otherwise, the normal background color is drawn (see the <b>-background</b> option). <i>Image</i> must be an image created using the Tk <b>image</b> command. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-title </b><i>text</i></dt> 
<dd>Sets the title to <i>text</i>. If <i>text</i> is <b>&quot;&quot;</b>, no title will be displayed.</dd> 
<dt><b>-topmargin </b><i>pixels</i></dt> 
<dd>If non-zero, overrides the computed size of the margin above the x2 axis. If <i>pixels</i> is <b>0</b>, the automatically computed size is used. The default is <b>0</b>.</dd> 
<dt><b>-width </b><i>pixels</i></dt> 
<dd>Specifies the requested width of the widget. The default is <b>5i</b>.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>crosshairs </b><i>operation </i>?<i>arg</i>?</dt> 
<dd>See the <small><b>CROSSHAIRS COMPONENT</b></small> section.</dd> 
<dt><i>pathName </i><b>element </b><i>operation </i>?<i>arg</i>?...</dt> 
<dd>See the <small><b>ELEMENT COMPONENTS</b></small> section.</dd> 
<dt><i>pathName </i><b>extents </b><i>item</i></dt> 
<dd>Returns the size of a particular item in the graph. <i>Item</i> must be either <b>leftmargin</b>, <b>rightmargin</b>, <b>topmargin</b>, <b>bottommargin</b>, <b>plotwidth</b>, or <b>plotheight</b>.</dd> 
<dt><i>pathName </i><b>grid </b><i>operation </i>?<i>arg</i>?...</dt> 
<dd>See the <small><b>GRID COMPONENT</b></small> section.</dd> 
<dt><i>pathName </i><b>invtransform </b><i>winX winY</i></dt> 
<dd>Performs an inverse coordinate transformation, mapping window coordinates back to graph coordinates, using the standard X-axis and Y-axis. Returns a list of containing the X-Y graph coordinates.</dd> 
<dt><i>pathName </i><b>inside </b><i>x y</i></dt> 
<dd>Returns <b>1</b> is the designated screen coordinate (<i>x</i> and <i>y</i>) is inside the plotting area and <b>0</b> otherwise.</dd> 
<dt><i>pathName </i><b>legend </b><i>operation </i>?<i>arg</i>?...</dt> 
<dd>See the <small><b>LEGEND COMPONENT</b></small> section.</dd> 
<dt><i>pathName </i><b>line</b><b> operation arg</b>...</dt> 
<dd>The operation is the same as <b>element</b>.</dd> 
<dt><i>pathName </i><b>marker </b><i>operation </i>?<i>arg</i>?...</dt> 
<dd>See the <small><b>MARKER COMPONENTS</b></small> section.</dd> 
<dt><i>pathName </i><b>postscript </b><i>operation </i>?<i>arg</i>?...</dt> 
<dd>See the <small><b>POSTSCRIPT COMPONENT</b></small> section.</dd> 
<dt><i>pathName </i><b>snap </b>?<i>switches</i>? <i>outputName</i></dt> 
<dd>Takes a snapshot of the graph, saving the output in <i>outputName</i>. The following switches are available.</dd>
</dl> <dl> 
<dt><b>-format</b> <i>format</i></dt> 
<dd>Specifies how the snapshot is output. <i>Format</i> may be one of the following listed below. The default is <b>photo</b>.</dd>
</dl> <dl> 
<dt><b>photo</b></dt> 
<dd>Saves a Tk photo image. <i>OutputName</i> represents the name of a Tk photo image that must already have been created.</dd> 
<dt><b>wmf</b></dt> 
<dd>Saves an Aldus Placeable Metafile. <i>OutputName</i> represents the filename where the metafile is written. If <i>outputName</i> is <b>CLIPBOARD</b>, then output is written directly to the Windows clipboard. This format is available only under Microsoft Windows.</dd> 
<dt><b>emf</b></dt> 
<dd>Saves an Enhanced Metafile. <i>OutputName</i> represents the filename where the metafile is written. If <i>outputName</i> is <b>CLIPBOARD</b>, then output is written directly to the Windows clipboard. This format is available only under Microsoft Windows.</dd>
</dl> <dl> 
<dt><b>-height</b> <i>size</i></dt> 
<dd>Specifies the height of the graph. <i>Size</i> is a screen distance. The graph will be redrawn using this dimension, rather than its current window height.</dd> 
<dt><b>-width</b> <i>size</i></dt> 
<dd>Specifies the width of the graph. <i>Size</i> is a screen distance. The graph will be redrawn using this dimension, rather than its current window width.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>transform </b><i>x y</i></dt> 
<dd>Performs a coordinate transformation, mapping graph coordinates to window coordinates, using the standard X-axis and Y-axis. Returns a list containing the X-Y screen coordinates.</dd> 
<dt><i>pathName </i><b>xaxis </b><i>operation</i> ?<i>arg</i>?...</dt> 
 
<dt><i>pathName </i><b>x2axis </b><i>operation</i> ?<i>arg</i>?...</dt> 
 
<dt><i>pathName </i><b>yaxis </b><i>operation</i> ?<i>arg</i>?...</dt> 
 
<dt><i>pathName </i><b>y2axis </b><i>operation</i> ?<i>arg</i>?...</dt> 
<dd>See the <small><b>AXIS COMPONENTS</b></small> section.</dd>
</dl> <h2>GRAPH COMPONENTS</h2>
<p>A graph is composed of several components: coordinate axes, data elements, legend, grid, cross hairs, postscript, and annotation markers. Instead of one big set of configuration options and operations, the graph is partitioned, where each component has its own configuration options and operations that specifically control that aspect or part of the graph.</p> <h3>AXIS COMPONENTS</h3>
<p>Four coordinate axes are automatically created: two X-coordinate axes (<b>x</b> and <b>x2</b>) and two Y-coordinate axes (<b>y</b>, and <b>y2</b>). By default, the axis <b>x</b> is located in the bottom margin, <b>y</b> in the left margin, <b>x2</b> in the top margin, and <b>y2</b> in the right margin.</p>
<p>An axis consists of the axis line, title, major and minor ticks, and tick labels. Major ticks are drawn at uniform intervals along the axis. Each tick is labeled with its coordinate value. Minor ticks are drawn at uniform intervals within major ticks.</p>
<p>The range of the axis controls what region of data is plotted. Data points outside the minimum and maximum limits of the axis are not plotted. By default, the minimum and maximum limits are determined from the data, but you can reset either limit.</p>
<p>You can have several axes. To create an axis, invoke the axis component and its create operation.</p> <pre>
# Create a new axis called &quot;tempAxis&quot;
.g axis create tempAxis</pre> <p>You map data elements to an axis using the element's -mapy and -mapx configuration options. They specify the coordinate axes an element is mapped onto.</p> <pre>
# Now map the tempAxis data to this axis.
.g element create &quot;e1&quot; -xdata $x -ydata $y -mapy tempAxis</pre> <p>Any number of axes can be displayed simultaneously. They are drawn in the margins surrounding the plotting area. The default axes <b>x</b> and <b>y</b> are drawn in the bottom and left margins. The axes <b>x2</b> and <b>y2</b> are drawn in top and right margins. By default, only <b>x</b> and <b>y</b> are shown. Note that the axes can have different scales.</p>
<p>To display a different axis or more than one axis, you invoke one of the following components: <b>xaxis</b>, <b>yaxis</b>, <b>x2axis</b>, and <b>y2axis</b>. Each component has a <b>use</b> operation that designates the axis (or axes) to be drawn in that corresponding margin: <b>xaxis</b> in the bottom, <b>yaxis</b> in the left, <b>x2axis</b> in the top, and <b>y2axis</b> in the right.</p> <pre>
# Display the axis tempAxis in the left margin.
.g yaxis use tempAxis</pre> <p>The <b>use</b> operation takes a list of axis names as its last argument. This is the list of axes to be drawn in this margin.</p>
<p>You can configure axes in many ways. The axis scale can be linear or logarithmic. The values along the axis can either monotonically increase or decrease. If you need custom tick labels, you can specify a Tcl procedure to format the label any way you wish. You can control how ticks are drawn, by changing the major tick interval or the number of minor ticks. You can define non-uniform tick intervals, such as for time-series plots.</p>
<dl> 
<dt><i>pathName </i><b>axis bind </b><i>tagName</i> ?<i>sequence</i>? ?<i>command</i>?</dt> 
<dd>Associates <i>command</i> with <i>tagName</i> such that whenever the event sequence given by <i>sequence</i> occurs for an axis with this tag, <i>command</i> will be invoked. The syntax is similar to the <b>bind</b> command except that it operates on graph axes, rather than widgets. See the <b>bind</b> manual entry for complete details on <i>sequence</i> and the substitutions performed on <i>command</i> before invoking it. <p>If all arguments are specified then a new binding is created, replacing any existing binding for the same <i>sequence</i> and <i>tagName</i>. If the first character of <i>command</i> is <b>+</b> then <i>command</i> augments an existing binding rather than replacing it. If no <i>command</i> argument is provided then the command currently associated with <i>tagName</i> and <i>sequence</i> (it's an error occurs if there's no such binding) is returned. If both <i>command</i> and <i>sequence</i> are missing then a list of all the event sequences for which bindings have been defined for <i>tagName</i>.</p> </dd> 
<dt><i>pathName </i><b>axis </b><b>cget </b><i>axisName </i><i>option</i></dt> 
<dd>Returns the current value of the option given by <i>option</i> for <i>axisName</i>. <i>Option</i> may be any option described below for the axis <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>axis </b><b>configure </b><i>axisName </i>?<i>axisName</i>?... ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options of <i>axisName</i>. Several axes can be changed. If <i>option</i> isn't specified, a list describing all the current options for <i>axisName</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the axis option <i>option</i> is set to <i>value</i>. The following options are valid for axes.</dd>
</dl> <dl> 
<dt><b>-bindtags </b><i>tagList</i></dt> 
<dd>Specifies the binding tags for the axis. <i>TagList</i> is a list of binding tag names. The tags and their order will determine how events for axes are handled. Each tag in the list matching the current event sequence will have its Tcl command executed. Implicitly the name of the element is always the first tag in the list. The default value is <b>all</b>.</dd> 
<dt><b>-color </b><i>color</i></dt> 
<dd>Sets the color of the axis and tick labels. The default is <b>black</b>.</dd> 
<dt><b>-command </b><i>prefix</i></dt> 
<dd>Specifies a Tcl command to be invoked when formatting the axis tick labels. <i>Prefix</i> is a string containing the name of a Tcl proc and any extra arguments for the procedure. This command is invoked for each major tick on the axis. Two additional arguments are passed to the procedure: the pathname of the widget and the current the numeric value of the tick. The procedure returns the formatted tick label. If <b>&quot;&quot;</b> is returned, no label will appear next to the tick. You can get the standard tick labels again by setting <i>prefix</i> to <b>&quot;&quot;</b>. The default is <b>&quot;&quot;</b>. <p>Please note that this procedure is invoked while the graph is redrawn. You may query configuration options. But do not them, because this can have unexpected results.</p> </dd> 
<dt><b>-descending </b><i>boolean</i></dt> 
<dd>Indicates whether the values along the axis are monotonically increasing or decreasing. If <i>boolean</i> is true, the axis values will be decreasing. The default is <b>0</b>.</dd> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>Indicates if the axis is displayed. If <i>boolean</i> is false the axis will be displayed. Any element mapped to the axis is displayed regardless. The default value is <b>0</b>.</dd> 
<dt><b>-justify </b><i>justify</i></dt> 
<dd>Specifies how the axis title should be justified. This matters only when the axis title contains more than one line of text. <i>Justify</i> must be <b>left</b>, <b>right</b>, or <b>center</b>. The default is <b>center</b>.</dd> 
<dt><b>-limits </b><i>formatStr</i></dt> 
<dd>Specifies a printf-like description to format the minimum and maximum limits of the axis. The limits are displayed at the top/bottom or left/right sides of the plotting area. <i>FormatStr</i> is a list of one or two format descriptions. If one description is supplied, both the minimum and maximum limits are formatted in the same way. If two, the first designates the format for the minimum limit, the second for the maximum. If <b>&quot;&quot;</b> is given as either description, then the that limit will not be displayed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Sets the width of the axis and tick lines. The default is <b>1</b> pixel.</dd> 
<dt><b>-logscale </b><i>boolean</i></dt> 
<dd>Indicates whether the scale of the axis is logarithmic or linear. If <i>boolean</i> is true, the axis is logarithmic. The default scale is linear.</dd> 
<dt><b>-loose </b><i>boolean</i></dt> 
<dd>Indicates whether the limits of the axis should fit the data points tightly, at the outermost data points, or loosely, at the outer tick intervals. If the axis limit is set with the -min or -max option, the axes are displayed tightly. If <i>boolean</i> is true, the axis range is &quot;loose&quot;. The default is <b>0</b>.</dd> 
<dt><b>-majorticks </b><i>majorList</i></dt> 
<dd>Specifies where to display major axis ticks. You can use this option to display ticks at non-uniform intervals. <i>MajorList</i> is a list of axis coordinates designating the location of major ticks. No minor ticks are drawn. If <i>majorList</i> is <b>&quot;&quot;</b>, major ticks will be automatically computed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-max </b><i>value</i></dt> 
<dd>Sets the maximum limit of <i>axisName</i>. Any data point greater than <i>value</i> is not displayed. If <i>value</i> is <b>&quot;&quot;</b>, the maximum limit is calculated using the largest data value. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-min </b><i>value</i></dt> 
<dd>Sets the minimum limit of <i>axisName</i>. Any data point less than <i>value</i> is not displayed. If <i>value</i> is <b>&quot;&quot;</b>, the minimum limit is calculated using the smallest data value. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-minorticks </b><i>minorList</i></dt> 
<dd>Specifies where to display minor axis ticks. You can use this option to display minor ticks at non-uniform intervals. <i>MinorList</i> is a list of real values, ranging from 0.0 to 1.0, designating the placement of a minor tick. No minor ticks are drawn if the <b>-majortick</b> option is also set. If <i>minorList</i> is <b>&quot;&quot;</b>, minor ticks will be automatically computed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-rotate </b><i>theta</i></dt> 
<dd>Specifies the how many degrees to rotate the axis tick labels. <i>Theta</i> is a real value representing the number of degrees to rotate the tick labels. The default is <b>0.0</b> degrees.</dd> 
<dt><b>-scrollcommand </b><i>command</i></dt> 
<dd>Specify the prefix for a command used to communicate with scrollbars for this axis, such as <i>.sbar set</i>.</dd> 
<dt><b>-scrollmax </b><i>value</i></dt> 
<dd>Sets the maximum limit of the axis scroll region. If <i>value</i> is <b>&quot;&quot;</b>, the maximum limit is calculated using the largest data value. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-scrollmin </b><i>value</i></dt> 
<dd>Sets the minimum limit of axis scroll region. If <i>value</i> is <b>&quot;&quot;</b>, the minimum limit is calculated using the smallest data value. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-showticks </b><i>boolean</i></dt> 
<dd>Indicates whether axis ticks should be drawn. If <i>boolean</i> is true, ticks are drawn. If false, only the axis line is drawn. The default is <b>1</b>.</dd> 
<dt><b>-stepsize </b><i>value</i></dt> 
<dd>Specifies the interval between major axis ticks. If <i>value</i> isn't a valid interval (must be less than the axis range), the request is ignored and the step size is automatically calculated.</dd> 
<dt><b>-subdivisions </b><i>number</i></dt> 
<dd>Indicates how many minor axis ticks are to be drawn. For example, if <i>number</i> is two, only one minor tick is drawn. If <i>number</i> is one, no minor ticks are displayed. The default is <b>2</b>.</dd> 
<dt><b>-tickfont </b><i>fontName</i></dt> 
<dd>Specifies the font for axis tick labels. The default is <b>*-Courier-Bold-R-Normal-*-100-*</b>.</dd> 
<dt><b>-ticklength </b><i>pixels</i></dt> 
<dd>Sets the length of major and minor ticks (minor ticks are half the length of major ticks). If <i>pixels</i> is less than zero, the axis will be inverted with ticks drawn pointing towards the plot. The default is <b>0.1i</b>.</dd> 
<dt><b>-title </b><i>text</i></dt> 
<dd>Sets the title of the axis. If <i>text</i> is <b>&quot;&quot;</b>, no axis title will be displayed.</dd> 
<dt><b>-titlealternate </b><i>boolean</i></dt> 
<dd>Indicates to display the axis title in its alternate location. Normally the axis title is centered along the axis. This option places the axis either to the right (horizontal axes) or above (vertical axes) the axis. The default is <b>0</b>.</dd> 
<dt><b>-titlecolor </b><i>color</i></dt> 
<dd>Sets the color of the axis title. The default is <b>black</b>.</dd> 
<dt><b>-titlefont </b><i>fontName</i></dt> 
<dd>Specifies the font for axis title. The default is <b>*-Helvetica-Bold-R-Normal-*-14-140-*</b>.</dd>
</dl>
<p>Axis configuration options may be also be set by the <b>option</b> command. The resource class is <b>Axis</b>. The resource names are the names of the axes (such as <b>x</b> or <b>x2</b>).</p> <pre>
option add *Graph.Axis.Color  blue
option add *Graph.x.LogScale  true
option add *Graph.x2.LogScale false</pre>  <dl> 
<dt><i>pathName </i><b>axis </b><b>create </b><i>axisName </i>?<i>option value</i>?...</dt> 
<dd>Creates a new axis by the name <i>axisName</i>. No axis by the same name can already exist. <i>Option</i> and <i>value</i> are described in above in the axis <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>axis </b><b>delete </b>?<i>axisName</i>?...</dt> 
<dd>Deletes the named axes. An axis is not really deleted until it is not longer in use, so it's safe to delete axes mapped to elements.</dd> 
<dt><i>pathName </i><b>axis invtransform </b><i>axisName value</i></dt> 
<dd>Performs the inverse transformation, changing the screen coordinate <i>value</i> to a graph coordinate, mapping the value mapped to <i>axisName</i>. Returns the graph coordinate.</dd> 
<dt><i>pathName </i><b>axis limits </b><i>axisName</i></dt> 
<dd>Returns a list of the minimum and maximum limits for <i>axisName</i>. The order of the list is <b>min max</b>.</dd> 
<dt><i>pathName </i><b>axis names </b>?<i>pattern</i>?...</dt> 
<dd>Returns a list of axes matching zero or more patterns. If no <i>pattern</i> argument is give, the names of all axes are returned.</dd> 
<dt><i>pathName </i><b>axis transform </b><i>axisName value</i></dt> 
<dd>Transforms the coordinate <i>value</i> to a screen coordinate by mapping the it to <i>axisName</i>. Returns the transformed screen coordinate.</dd> 
<dt><i>pathName </i><b>axis view </b><i>axisName</i></dt> 
<dd>Change the viewable area of this axis. Use as an argument to a scrollbar's &quot;<i>-command</i>&quot;.</dd>
</dl>
<p>The default axes are <b>x</b>, <b>y</b>, <b>x2</b>, and <b>y2</b>. But you can display more than four axes simultaneously. You can also swap in a different axis with <b>use</b> operation of the special axis components: <b>xaxis</b>, <b>x2axis</b>, <b>yaxis</b>, and <b>y2axis</b>.</p> <pre>
.g create axis temp
.g create axis time
...
.g xaxis use temp
.g yaxis use time</pre> <p>Only the axes specified for use are displayed on the screen.</p>
<p>The <b>xaxis</b>, <b>x2axis</b>, <b>yaxis</b>, and <b>y2axis</b> components operate on an axis location rather than a specific axis like the more general <b>axis</b> component does. They implicitly control the axis that is currently using to that location. By default, <b>xaxis</b> uses the <b>x</b> axis, <b>yaxis</b> uses <b>y</b>, <b>x2axis</b> uses <b>x2</b>, and <b>y2axis</b> uses <b>y2</b>. When more than one axis is displayed in a margin, it represents the first axis displayed.</p>
<p>The following operations are available for axes. They mirror exactly the operations of the <b>axis</b> component. The <i>axis</i> argument must be <b>xaxis</b>, <b>x2axis</b>, <b>yaxis</b>, or <b>y2axis</b>. This feature is deprecated since more than one axis can now be used a margin. You should only use the <b>xaxis</b>, <b>x2axis</b>, <b>yaxis</b>, and <b>y2axis</b> components with the <b>use</b> operation. For all other operations, use the general <b>axis</b> component instead.</p>
<dl> 
<dt><i>pathName </i><i>axis </i><b>cget </b><i>option</i></dt> 
 
<dt><i>pathName </i><i>axis </i><b>configure </b>?<i>option value</i>?...</dt> 
 
<dt><i>pathName </i><i>axis</i><b> invtransform </b><i>value</i></dt> 
 
<dt><i>pathName </i><i>axis </i><b>limits</b></dt> 
 
<dt><i>pathName </i><i>axis</i><b> transform </b><i>value</i></dt> 
 
<dt><i>pathName </i><i>axis</i><b> use </b>?<i>axisName</i>?</dt> 
<dd>Designates the axis <i>axisName</i> is to be displayed at this location. <i>AxisName</i> can not be already in use at another location. This command returns the name of the axis currently using this location.</dd>
</dl> <h3>CROSSHAIRS COMPONENT</h3>
<p>Cross hairs consist of two intersecting lines (one vertical and one horizontal) drawn completely across the plotting area. They are used to position the mouse in relation to the coordinate axes. Cross hairs differ from line markers in that they are implemented using XOR drawing primitives. This means that they can be quickly drawn and erased without redrawing the entire graph. Note that crosshair are enabled by calling <b>Blt_Crosshairs</b> and turned off by calling <b>Blt_ResetCrosshairs</b>. Similarly call <b>Blt_ZoomStack</b> for zooming.</p>
<p>The following operations are available for cross hairs:</p>
<dl> 
<dt><i>pathName </i><b>crosshairs cget </b><i>option</i></dt> 
<dd>Returns the current value of the cross hairs configuration option given by <i>option</i>. <i>Option</i> may be any option described below for the cross hairs <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>crosshairs configure </b>?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options of the cross hairs. If <i>option</i> isn't specified, a list describing all the current options for the cross hairs is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the cross hairs option <i>option</i> is set to <i>value</i>. The following options are available for cross hairs.</dd>
</dl> <dl> 
<dt><b>-color </b><i>color</i></dt> 
<dd>Sets the color of the cross hairs. The default is <b>black</b>.</dd> 
<dt><b>-dashes </b><i>dashList</i></dt> 
<dd>Sets the dash style of the cross hairs. <i>DashList</i> is a list of up to 11 numbers that alternately represent the lengths of the dashes and gaps on the cross hair lines. Each number must be between 1 and 255. If <i>dashList</i> is <b>&quot;&quot;</b>, the cross hairs will be solid lines.</dd> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>Indicates whether cross hairs are drawn. If <i>boolean</i> is true, cross hairs are not drawn. The default is <b>yes</b>.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Set the width of the cross hair lines. The default is <b>1</b>.</dd> 
<dt><b>-position </b><i>pos</i></dt> 
<dd>Specifies the screen position where the cross hairs intersect. <i>Pos</i> must be in the form &quot;<i>@x,y</i>&quot;, where <i>x</i> and <i>y</i> are the window coordinates of the intersection.</dd>
</dl>
<p>Cross hairs configuration options may be also be set by the <b>option</b> command. The resource name and class are <b>crosshairs</b> and <b>Crosshairs</b> respectively.</p> <pre>
option add *Graph.Crosshairs.LineWidth 2
option add *Graph.Crosshairs.Color     red</pre>  <dl> 
<dt><i>pathName </i><b>crosshairs off</b></dt> 
<dd>Turns off the cross hairs.</dd> 
<dt><i>pathName </i><b>crosshairs on</b></dt> 
<dd>Turns on the display of the cross hairs.</dd> 
<dt><i>pathName </i><b>crosshairs toggle</b></dt> 
<dd>Toggles the current state of the cross hairs, alternately mapping and unmapping the cross hairs.</dd>
</dl> <h3>ELEMENT COMPONENTS</h3>
<p>A data element represents a set of data. It contains x and y vectors containing the coordinates of the data points. Elements can be displayed with a symbol at each data point and lines connecting the points. Elements also control the appearance of the data, such as the symbol type, line width, color etc.</p>
<p>When new data elements are created, they are automatically added to a list of displayed elements. The display list controls what elements are drawn and in what order.</p>
<p>The following operations are available for elements.</p>
<dl> 
<dt><i>pathName </i><b>element activate </b><i>elemName </i>?<i>index</i>?...</dt> 
<dd>Specifies the data points of element <i>elemName</i> to be drawn using active foreground and background colors. <i>ElemName</i> is the name of the element and <i>index</i> is a number representing the index of the data point. If no indices are present then all data points become active.</dd> 
<dt><i>pathName </i><b>element bind </b><i>tagName</i> ?<i>sequence</i>? ?<i>command</i>?</dt> 
<dd>Associates <i>command</i> with <i>tagName</i> such that whenever the event sequence given by <i>sequence</i> occurs for an element with this tag, <i>command</i> will be invoked. The syntax is similar to the <b>bind</b> command except that it operates on graph elements, rather than widgets. See the <b>bind</b> manual entry for complete details on <i>sequence</i> and the substitutions performed on <i>command</i> before invoking it. <p>If all arguments are specified then a new binding is created, replacing any existing binding for the same <i>sequence</i> and <i>tagName</i>. If the first character of <i>command</i> is <b>+</b> then <i>command</i> augments an existing binding rather than replacing it. If no <i>command</i> argument is provided then the command currently associated with <i>tagName</i> and <i>sequence</i> (it's an error occurs if there's no such binding) is returned. If both <i>command</i> and <i>sequence</i> are missing then a list of all the event sequences for which bindings have been defined for <i>tagName</i>.</p> </dd> 
<dt><i>pathName </i><b>element cget </b><i>elemName </i><i>option</i></dt> 
<dd>Returns the current value of the element configuration option given by <i>option</i>. <i>Option</i> may be any of the options described below for the element <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>element closest </b><i>x y</i> <i>varName</i> ?<i>option value</i>?... ?<i>elemName</i>?...</dt> 
<dd> <p>Searches for the data point closest to the window coordinates <i>x</i> and <i>y</i>. By default, all elements are searched. Hidden elements (see the <b>-hide</b> option is false) are ignored. You can limit the search by specifying only the elements you want to be considered. <i>ElemName</i> must be the name of an element that is not be hidden. <i>VarName</i> is the name of a Tcl array variable and will contain the search results: the name of the closest element, the index of the closest data point, and the graph coordinates of the point. Returns <b>0</b>, if no data point within the threshold distance can be found, otherwise <b>1</b> is returned. The following <i>option</i>-<i>value</i> pairs are available.</p> </dd>
</dl> <dl> 
<dt><b>-along </b><i>direction</i></dt> 
<dd>Search for the closest element using the following criteria:</dd>
</dl> <dl> 
<dt><b>x</b></dt> 
<dd>Find closest element vertically from the given X-coordinate.</dd> 
<dt><b>y</b></dt> 
<dd>Find the closest element horizontally from the given Y-coordinate.</dd> 
<dt><b>both</b></dt> 
<dd>Find the closest element for the given point (using both the X and Y coordinates).</dd>
</dl> <dl> 
<dt><b>-halo </b><i>pixels</i></dt> 
<dd>Specifies a threshold distance where selected data points are ignored. <i>Pixels</i> is a valid screen distance, such as <b>2</b> or <b>1.2i</b>. If this option isn't specified, then it defaults to the value of the graph's <b>-halo</b> option.</dd> 
<dt><b>-interpolate </b><i>string</i></dt> 
<dd>Indicates whether to consider projections that lie along the line segments connecting data points when searching for the closest point. The default value is <b>0</b>. The values for <i>string</i> are described below.</dd>
</dl> <dl> 
<dt><b>no</b></dt> 
<dd>Search only for the closest data point.</dd> 
<dt><b>yes</b></dt> 
<dd>Search includes projections that lie along the line segments connecting the data points.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>element configure </b><i>elemName </i>?<i>elemName</i>... ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options for elements. Several elements can be modified at the same time. If <i>option</i> isn't specified, a list describing all the current options for <i>elemName</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing the option <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the element option <i>option</i> is set to <i>value</i>. The following options are valid for elements.</dd>
</dl> <dl> 
<dt><b>-activepen </b><i>penName</i></dt> 
<dd>Specifies pen to use to draw active element. If <i>penName</i> is <b>&quot;&quot;</b>, no active elements will be drawn. The default is <b>activeLine</b>.</dd> 
<dt><b>-bindtags </b><i>tagList</i></dt> 
<dd>Specifies the binding tags for the element. <i>TagList</i> is a list of binding tag names. The tags and their order will determine how events are handled for elements. Each tag in the list matching the current event sequence will have its Tcl command executed. Implicitly the name of the element is always the first tag in the list. The default value is <b>all</b>.</dd> 
<dt><b>-color </b><i>color</i></dt> 
<dd>Sets the color of the traces connecting the data points.</dd> 
<dt><b>-dashes </b><i>dashList</i></dt> 
<dd>Sets the dash style of element line. <i>DashList</i> is a list of up to 11 numbers that alternately represent the lengths of the dashes and gaps on the element line. Each number must be between 1 and 255. If <i>dashList</i> is <b>&quot;&quot;</b>, the lines will be solid.</dd> 
<dt><b>-data </b><i>coordList</i></dt> 
<dd>Specifies the X-Y coordinates of the data. <i>CoordList</i> is a list of numeric expressions representing the X-Y coordinate pairs of each data point.</dd> 
<dt><b>-fill </b><i>color</i></dt> 
<dd>Sets the interior color of symbols. If <i>color</i> is <b>&quot;&quot;</b>, then the interior of the symbol is transparent. If <i>color</i> is <b>defcolor</b>, then the color will be the same as the <b>-color</b> option. The default is <b>defcolor</b>.</dd> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>Indicates whether the element is displayed. The default is <b>no</b>.</dd> 
<dt><b>-label </b><i>text</i></dt> 
<dd>Sets the element's label in the legend. If <i>text</i> is <b>&quot;&quot;</b>, the element will have no entry in the legend. The default label is the element's name.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Sets the width of the connecting lines between data points. If <i>pixels</i> is <b>0</b>, no connecting lines will be drawn between symbols. The default is <b>0</b>.</dd> 
<dt><b>-mapx </b><i>xAxis</i></dt> 
<dd>Selects the X-axis to map the element's X-coordinates onto. <i>XAxis</i> must be the name of an axis. The default is <b>x</b>.</dd> 
<dt><b>-mapy </b><i>yAxis</i></dt> 
<dd>Selects the Y-axis to map the element's Y-coordinates onto. <i>YAxis</i> must be the name of an axis. The default is <b>y</b>.</dd> 
<dt><b>-offdash </b><i>color</i></dt> 
<dd>Sets the color of the stripes when traces are dashed (see the <b>-dashes</b> option). If <i>color</i> is <b>&quot;&quot;</b>, then the &quot;off&quot; pixels will represent gaps instead of stripes. If <i>color</i> is <b>defcolor</b>, then the color will be the same as the <b>-color</b> option. The default is <b>defcolor</b>.</dd> 
<dt><b>-outline </b><i>color</i></dt> 
<dd>Sets the color or the outline around each symbol. If <i>color</i> is <b>&quot;&quot;</b>, then no outline is drawn. If <i>color</i> is <b>defcolor</b>, then the color will be the same as the <b>-color</b> option. The default is <b>defcolor</b>.</dd> 
<dt><b>-pen </b><i>penname</i></dt> 
<dd>Set the pen to use for this element.</dd> 
<dt><b>-outlinewidth </b><i>pixels</i></dt> 
<dd>Sets the width of the outline bordering each symbol. If <i>pixels</i> is <b>0</b>, no outline will be drawn. The default is <b>1</b>.</dd> 
<dt><b>-pixels </b><i>pixels</i></dt> 
<dd>Sets the size of symbols. If <i>pixels</i> is <b>0</b>, no symbols will be drawn. The default is <b>0.125i</b>.</dd> 
<dt><b>-scalesymbols </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, the size of the symbols drawn for <i>elemName</i> will change with scale of the X-axis and Y-axis. At the time this option is set, the current ranges of the axes are saved as the normalized scales (i.e scale factor is 1.0) and the element is drawn at its designated size (see the <b>-pixels</b> option). As the scale of the axes change, the symbol will be scaled according to the smaller of the X-axis and Y-axis scales. If <i>boolean</i> is false, the element's symbols are drawn at the designated size, regardless of axis scales. The default is <b>0</b>.</dd> 
<dt><b>-smooth </b><i>smooth</i></dt> 
<dd>Specifies how connecting line segments are drawn between data points. <i>Smooth</i> can be either <b>linear</b>, <b>step</b>, <b>natural</b>, or <b>quadratic</b>. If <i>smooth</i> is <b>linear</b>, a single line segment is drawn, connecting both data points. When <i>smooth</i> is <b>step</b>, two line segments are drawn. The first is a horizontal line segment that steps the next X-coordinate. The second is a vertical line, moving to the next Y-coordinate. Both <i>natural</i> and <i>quadratic</i> generate multiple segments between data points. If <i>natural</i>, the segments are generated using a cubic spline. If <i>quadratic</i>, a quadratic spline is used. The default is <i>linear</i>.</dd> 
<dt><b>-styles </b><i>styleList</i></dt> 
<dd>Specifies what pen to use based on the range of weights given. <i>StyleList</i> is a list of style specifications. Each style specification, in turn, is a list consisting of a pen name, and optionally a minimum and maximum range. Data points whose weight (see the <b>-weight</b> option) falls in this range, are drawn with this pen. If no range is specified it defaults to the index of the pen in the list. Note that this affects only symbol attributes. Line attributes, such as line width, dashes, etc. are ignored.</dd> 
<dt><b>-symbol </b><i>symbol</i></dt> 
<dd>Specifies the symbol for data points. <i>Symbol</i> can be either <b>square</b>, <b>circle</b>, <b>diamond</b>, <b>plus</b>, <b>cross</b>, <b>splus</b>, <b>scross</b>, <b>triangle</b>, <b>&quot;&quot;</b> (where no symbol is drawn), or a bitmap. Bitmaps are specified as &quot;<i>source</i> ?<i>mask</i>?&quot;, where <i>source</i> is the name of the bitmap, and <i>mask</i> is the bitmap's optional mask. The default is <b>circle</b>.</dd> 
<dt><b>-trace </b><i>direction</i></dt> 
<dd>Indicates whether connecting lines between data points (whose X-coordinate values are either increasing or decreasing) are drawn. <i>Direction</i> must be <b>increasing</b>, <b>decreasing</b>, or <b>both</b>. For example, if <i>direction</i> is <b>increasing</b>, connecting lines will be drawn only between those data points where X-coordinate values are monotonically increasing. If <i>direction</i> is <b>both</b>, connecting lines will be draw between all data points. The default is <b>both</b>.</dd> 
<dt><b>-weights </b><i>wVec</i></dt> 
<dd>Specifies the weights of the individual data points. This, with the list pen styles (see the <b>-styles</b> option), controls how data points are drawn. <i>WVec</i> is the name of a BLT vector or a list of numeric expressions representing the weights for each data point.</dd> 
<dt><b>-xdata </b><i>xVec</i></dt> 
<dd>Specifies the X-coordinates of the data. <i>XVec</i> is the name of a BLT vector or a list of numeric expressions.</dd> 
<dt><b>-ydata </b><i>yVec</i></dt> 
<dd>Specifies the Y-coordinates of the data. <i>YVec</i> is the name of a BLT vector or a list of numeric expressions.</dd>
</dl>
<p>Element configuration options may also be set by the <b>option</b> command. The resource class is <b>Element</b>. The resource name is the name of the element.</p> <pre>
option add *Graph.Element.symbol line
option add *Graph.e1.symbol line</pre>  <dl> 
<dt><i>pathName </i><b>element create </b><i>elemName</i> ?<i>option value</i>?...</dt> 
<dd>Creates a new element <i>elemName</i>. It's an error is an element <i>elemName</i> already exists. If additional arguments are present, they specify options valid for the element <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>element deactivate </b><i>elemName</i> ?<i>elemName</i>?...</dt> 
<dd>Deactivates all the elements matching <i>pattern</i>. Elements whose names match any of the patterns given are redrawn using their normal colors.</dd> 
<dt><i>pathName </i><b>element delete</b> ?<i>elemName</i>?...</dt> 
<dd>Deletes all the named elements. The graph is automatically redrawn.</dd> 
<dt><i>pathName </i><b>element exists </b><i>elemName</i></dt> 
<dd>Returns <b>1</b> if an element <i>elemName</i> currently exists and <b>0</b> otherwise.</dd> 
<dt><i>pathName </i><b>element names </b>?<i>pattern</i>?...</dt> 
<dd>Returns the elements matching one or more pattern. If no <i>pattern</i> is given, the names of all elements is returned.</dd> 
<dt><i>pathName </i><b>element show</b> ?<i>nameList</i>?</dt> 
<dd>Queries or modifies the element display list. The element display list designates the elements drawn and in what order. <i>NameList</i> is a list of elements to be displayed in the order they are named. If there is no <i>nameList</i> argument, the current display list is returned.</dd> 
<dt><i>pathName </i><b>element type</b> <i>elemName</i></dt> 
<dd>Returns the type of <i>elemName</i>. If the element is a bar element, the commands returns the string <b>&quot;bar&quot;</b>, otherwise it returns <b>&quot;line&quot;</b>.</dd>
</dl>
 <h3>GRID COMPONENT</h3>
<p>Grid lines extend from the major and minor ticks of each axis horizontally or vertically across the plotting area. The following operations are available for grid lines.</p>
<dl> 
<dt><i>pathName </i><b>grid cget </b><i>option</i></dt> 
<dd>Returns the current value of the grid line configuration option given by <i>option</i>. <i>Option</i> may be any option described below for the grid <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>grid configure</b> ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options for grid lines. If <i>option</i> isn't specified, a list describing all the current grid options for <i>pathName</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the grid line option <i>option</i> is set to <i>value</i>. The following options are valid for grid lines.</dd>
</dl> <dl> 
<dt><b>-color </b><i>color</i></dt> 
<dd>Sets the color of the grid lines. The default is <b>black</b>.</dd> 
<dt><b>-dashes </b><i>dashList</i></dt> 
<dd>Sets the dash style of the grid lines. <i>DashList</i> is a list of up to 11 numbers that alternately represent the lengths of the dashes and gaps on the grid lines. Each number must be between 1 and 255. If <i>dashList</i> is <b>&quot;&quot;</b>, the grid will be solid lines.</dd> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>Indicates whether the grid should be drawn. If <i>boolean</i> is true, grid lines are not shown. The default is <b>yes</b>.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Sets the width of grid lines. The default width is <b>1</b>.</dd> 
<dt><b>-mapx </b><i>xAxis</i></dt> 
<dd>Specifies the X-axis to display grid lines. <i>XAxis</i> must be the name of an axis or <b>&quot;&quot;</b> for no grid lines. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-mapy </b><i>yAxis</i></dt> 
<dd>Specifies the Y-axis to display grid lines. <i>YAxis</i> must be the name of an axis or <b>&quot;&quot;</b> for no grid lines. The default is <b>y</b>.</dd> 
<dt><b>-minor </b><i>boolean</i></dt> 
<dd>Indicates whether the grid lines should be drawn for minor ticks. If <i>boolean</i> is true, the lines will appear at minor tick intervals. The default is <b>1</b>.</dd>
</dl>
<p>Grid configuration options may also be set by the <b>option</b> command. The resource name and class are <b>grid</b> and <b>Grid</b> respectively.</p> <pre>
option add *Graph.grid.LineWidth 2
option add *Graph.Grid.Color     black</pre> 
<dl> 
<dt><b>-raised </b><i>boolean</i></dt> 
<dd>Grid is to be raised or drawn over elements.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>grid off</b></dt> 
<dd>Turns off the display the grid lines.</dd> 
<dt><i>pathName </i><b>grid on</b></dt> 
<dd>Turns on the display the grid lines.</dd> 
<dt><i>pathName </i><b>grid toggle</b></dt> 
<dd>Toggles the display of the grid.</dd>
</dl> <h3>LEGEND COMPONENT</h3>
<p>The legend displays a list of the data elements. Each entry consists of the element's symbol and label. The legend can appear in any margin (the default location is in the right margin). It can also be positioned anywhere within the plotting area.</p>
<p>The following operations are valid for the legend.</p>
<dl> 
<dt><i>pathName </i><b>legend activate </b><i>pattern</i>...</dt> 
<dd>Selects legend entries to be drawn using the active legend colors and relief. All entries whose element names match <i>pattern</i> are selected. To be selected, the element name must match only one <i>pattern</i>.</dd> 
<dt><i>pathName </i><b>legend bind </b><i>tagName</i> ?<i>sequence</i>? ?<i>command</i>?</dt> 
<dd>Associates <i>command</i> with <i>tagName</i> such that whenever the event sequence given by <i>sequence</i> occurs for a legend entry with this tag, <i>command</i> will be invoked. Implicitly the element names in the entry are tags. The syntax is similar to the <b>bind</b> command except that it operates on legend entries, rather than widgets. See the <b>bind</b> manual entry for complete details on <i>sequence</i> and the substitutions performed on <i>command</i> before invoking it. <p>If all arguments are specified then a new binding is created, replacing any existing binding for the same <i>sequence</i> and <i>tagName</i>. If the first character of <i>command</i> is <b>+</b> then <i>command</i> augments an existing binding rather than replacing it. If no <i>command</i> argument is provided then the command currently associated with <i>tagName</i> and <i>sequence</i> (it's an error occurs if there's no such binding) is returned. If both <i>command</i> and <i>sequence</i> are missing then a list of all the event sequences for which bindings have been defined for <i>tagName</i>.</p> </dd> 
<dt><i>pathName </i><b>legend cget </b><i>option</i></dt> 
<dd>Returns the current value of a legend configuration option. <i>Option</i> may be any option described below in the legend <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>legend configure </b>?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options for the legend. If <i>option</i> isn't specified, a list describing the current legend options for <i>pathName</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the legend option <i>option</i> is set to <i>value</i>. The following options are valid for the legend.</dd>
</dl> <dl> 
<dt><b>-activebackground </b><i>color</i></dt> 
<dd>Sets the background color for active legend entries. All legend entries marked active (see the legend <b>activate</b> operation) are drawn using this background color.</dd> 
<dt><b>-activeborderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the outside edge of the active legend entries. The default is <b>2</b>.</dd> 
<dt><b>-activeforeground </b><i>color</i></dt> 
<dd>Sets the foreground color for active legend entries. All legend entries marked as active (see the legend <b>activate</b> operation) are drawn using this foreground color.</dd> 
<dt><b>-activerelief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect desired for active legend entries. <i>Relief</i> denotes how the interior of the entry should appear relative to the legend; for example, <b>raised</b> means the entry should appear to protrude from the legend, relative to the surface of the legend. The default is <b>flat</b>.</dd> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd>Tells how to position the legend relative to the positioning point for the legend. This is dependent on the value of the <b>-position</b> option. The default is <b>center</b>.</dd>
</dl> <dl> 
<dt><b>left</b> or <b>right</b></dt> 
<dd>The anchor describes how to position the legend vertically.</dd> 
<dt><b>top</b> or <b>bottom</b></dt> 
<dd>The anchor describes how to position the legend horizontally.</dd> 
<dt><b>@x,y</b></dt> 
<dd>The anchor specifies how to position the legend relative to the positioning point. For example, if <i>anchor</i> is <b>center</b> then the legend is centered on the point; if <i>anchor</i> is <b>n</b> then the legend will be drawn such that the top center point of the rectangular region occupied by the legend will be at the positioning point.</dd> 
<dt><b>plotarea</b></dt> 
<dd>The anchor specifies how to position the legend relative to the plotting area. For example, if <i>anchor</i> is <b>center</b> then the legend is centered in the plotting area; if <i>anchor</i> is <b>ne</b> then the legend will be drawn such that occupies the upper right corner of the plotting area.</dd>
</dl> <dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the background color of the legend. If <i>color</i> is <b>&quot;&quot;</b>, the legend background with be transparent.</dd> 
<dt><b>-bindtags </b><i>tagList</i></dt> 
<dd>Specifies the binding tags for legend entries. <i>TagList</i> is a list of binding tag names. The tags and their order will determine how events are handled for legend entries. Each tag in the list matching the current event sequence will have its Tcl command executed. The default value is <b>all</b>.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the outside edge of the legend (if such border is being drawn; the <b>relief</b> option determines this). The default is <b>2</b> pixels.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd><i>FontName</i> specifies a font to use when drawing the labels of each element into the legend. The default is <b>*-Helvetica-Bold-R-Normal-*-12-120-*</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Sets the foreground color of the text drawn for the element's label. The default is <b>black</b>.</dd> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>Indicates whether the legend should be displayed. If <i>boolean</i> is true, the legend will not be draw. The default is <b>no</b>.</dd> 
<dt><b>-ipadx </b><i>pad</i></dt> 
<dd>Sets the amount of internal padding to be added to the width of each legend entry. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the left side of the legend entry is padded by the first distance and the right side by the second. If <i>pad</i> is just one distance, both the left and right sides are padded evenly. The default is <b>2</b>.</dd> 
<dt><b>-ipady </b><i>pad</i></dt> 
<dd>Sets an amount of internal padding to be added to the height of each legend entry. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the top of the entry is padded by the first distance and the bottom by the second. If <i>pad</i> is just one distance, both the top and bottom of the entry are padded evenly. The default is <b>2</b>.</dd> 
<dt><b>-padx </b><i>pad</i></dt> 
<dd>Sets the padding to the left and right exteriors of the legend. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the left side of the legend is padded by the first distance and the right side by the second. If <i>pad</i> has just one distance, both the left and right sides are padded evenly. The default is <b>4</b>.</dd> 
<dt><b>-pady </b><i>pad</i></dt> 
<dd>Sets the padding above and below the legend. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the area above the legend is padded by the first distance and the area below by the second. If <i>pad</i> is just one distance, both the top and bottom areas are padded evenly. The default is <b>0</b>.</dd> 
<dt><b>-position </b><i>pos</i></dt> 
<dd>Specifies where the legend is drawn. The <b>-anchor</b> option also affects where the legend is positioned. If <i>pos</i> is <b>left</b>, <b>left</b>, <b>top</b>, or <b>bottom</b>, the legend is drawn in the specified margin. If <i>pos</i> is <b>plotarea</b>, then the legend is drawn inside the plotting area at a particular anchor. If <i>pos</i> is in the form &quot;<i>@x,y</i>&quot;, where <i>x</i> and <i>y</i> are the window coordinates, the legend is drawn in the plotting area at the specified coordinates. The default is <b>right</b>.</dd> 
<dt><b>-raised </b><i>boolean</i></dt> 
<dd>Indicates whether the legend is above or below the data elements. This matters only if the legend is in the plotting area. If <i>boolean</i> is true, the legend will be drawn on top of any elements that may overlap it. The default is <b>no</b>.</dd> 
<dt><b>-relief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect for the border around the legend. <i>Relief</i> specifies how the interior of the legend should appear relative to the graph; for example, <b>raised</b> means the legend should appear to protrude from the graph, relative to the surface of the graph. The default is <b>sunken</b>.</dd>
</dl>
<p>Legend configuration options may also be set by the <b>option</b> command. The resource name and class are <b>legend</b> and <b>Legend</b> respectively.</p> <pre>
option add *Graph.legend.Foreground blue
option add *Graph.Legend.Relief     raised</pre>  <dl> 
<dt><i>pathName </i><b>legend deactivate </b><i>pattern</i>...</dt> 
<dd>Selects legend entries to be drawn using the normal legend colors and relief. All entries whose element names match <i>pattern</i> are selected. To be selected, the element name must match only one <i>pattern</i>.</dd> 
<dt><i>pathName </i><b>legend get </b><i>pos</i></dt> 
<dd>Returns the name of the element whose entry is at the screen position <i>pos</i> in the legend. <i>Pos</i> must be in the form &quot;<i>@x,y</i>&quot;, where <i>x</i> and <i>y</i> are window coordinates. If the given coordinates do not lie over a legend entry, <b>&quot;&quot;</b> is returned.</dd>
</dl> <h3>PEN COMPONENTS</h3>
<p>Pens define attributes (both symbol and line style) for elements. Pens mirror the configuration options of data elements that pertain to how symbols and lines are drawn. Data elements use pens to determine how they are drawn. A data element may use several pens at once. In this case, the pen used for a particular data point is determined from each element's weight vector (see the element's <b>-weight</b> and <b>-style</b> options).</p>
<p>One pen, called <b>activeLine</b>, is automatically created. It's used as the default active pen for elements. So you can change the active attributes for all elements by simply reconfiguring this pen.</p> <pre>
.g pen configure &quot;activeLine&quot; -color green</pre> <p>You can create and use several pens. To create a pen, invoke the pen component and its create operation.</p> <pre>
.g pen create myPen</pre> <p>You map pens to a data element using either the element's <b>-pen</b> or <b>-activepen</b> options.</p> <pre>
.g element create &quot;line1&quot; -xdata $x -ydata $tempData \
    -pen myPen</pre> <p>An element can use several pens at once. This is done by specifying the name of the pen in the element's style list (see the <b>-styles</b> option).</p> <pre>
.g element configure &quot;line1&quot; -styles { myPen 2.0 3.0 }</pre> <p>This says that any data point with a weight between 2.0 and 3.0 is to be drawn using the pen <b>myPen</b>. All other points are drawn with the element's default attributes.</p>
<p>The following operations are available for pen components.</p>
<dl> 
<dt><i>pathName </i><b>pen </b><b>cget </b><i>penName </i><i>option</i></dt> 
<dd>Returns the current value of the option given by <i>option</i> for <i>penName</i>. <i>Option</i> may be any option described below for the pen <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>pen </b><b>configure </b><i>penName </i>?<i>penName</i>... ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options of <i>penName</i>. Several pens can be modified at once. If <i>option</i> isn't specified, a list describing the current options for <i>penName</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the pen option <i>option</i> is set to <i>value</i>. The following options are valid for pens.</dd>
</dl> <dl> 
<dt><b>-color </b><i>color</i></dt> 
<dd>Sets the color of the traces connecting the data points.</dd> 
<dt><b>-dashes </b><i>dashList</i></dt> 
<dd>Sets the dash style of element line. <i>DashList</i> is a list of up to 11 numbers that alternately represent the lengths of the dashes and gaps on the element line. Each number must be between 1 and 255. If <i>dashList</i> is <b>&quot;&quot;</b>, the lines will be solid.</dd> 
<dt><b>-fill </b><i>color</i></dt> 
<dd>Sets the interior color of symbols. If <i>color</i> is <b>&quot;&quot;</b>, then the interior of the symbol is transparent. If <i>color</i> is <b>defcolor</b>, then the color will be the same as the <b>-color</b> option. The default is <b>defcolor</b>.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Sets the width of the connecting lines between data points. If <i>pixels</i> is <b>0</b>, no connecting lines will be drawn between symbols. The default is <b>0</b>.</dd> 
<dt><b>-offdash </b><i>color</i></dt> 
<dd>Sets the color of the stripes when traces are dashed (see the <b>-dashes</b> option). If <i>color</i> is <b>&quot;&quot;</b>, then the &quot;off&quot; pixels will represent gaps instead of stripes. If <i>color</i> is <b>defcolor</b>, then the color will be the same as the <b>-color</b> option. The default is <b>defcolor</b>.</dd> 
<dt><b>-outline </b><i>color</i></dt> 
<dd>Sets the color or the outline around each symbol. If <i>color</i> is <b>&quot;&quot;</b>, then no outline is drawn. If <i>color</i> is <b>defcolor</b>, then the color will be the same as the <b>-color</b> option. The default is <b>defcolor</b>.</dd> 
<dt><b>-outlinewidth </b><i>pixels</i></dt> 
<dd>Sets the width of the outline bordering each symbol. If <i>pixels</i> is <b>0</b>, no outline will be drawn. The default is <b>1</b>.</dd> 
<dt><b>-pixels </b><i>pixels</i></dt> 
<dd>Sets the size of symbols. If <i>pixels</i> is <b>0</b>, no symbols will be drawn. The default is <b>0.125i</b>.</dd> 
<dt><b>-symbol </b><i>symbol</i></dt> 
<dd>Specifies the symbol for data points. <i>Symbol</i> can be either <b>square</b>, <b>circle</b>, <b>diamond</b>, <b>plus</b>, <b>cross</b>, <b>splus</b>, <b>scross</b>, <b>triangle</b>, <b>&quot;&quot;</b> (where no symbol is drawn), or a bitmap. Bitmaps are specified as &quot;<i>source</i> ?<i>mask</i>?&quot;, where <i>source</i> is the name of the bitmap, and <i>mask</i> is the bitmap's optional mask. The default is <b>circle</b>.</dd> 
<dt><b>-type </b><i>elemType</i></dt> 
<dd>Specifies the type of element the pen is to be used with. This option should only be employed when creating the pen. This is for those that wish to mix different types of elements (bars and lines) on the same graph. The default type is &quot;line&quot;.</dd>
</dl>
<p>Pen configuration options may be also be set by the <b>option</b> command. The resource class is <b>Pen</b>. The resource names are the names of the pens.</p> <pre>
option add *Graph.Pen.Color  blue
option add *Graph.activeLine.color  green</pre>  <dl> 
<dt><i>pathName </i><b>pen </b><b>create </b><i>penName </i>?<i>option value</i>?...</dt> 
<dd>Creates a new pen by the name <i>penName</i>. No pen by the same name can already exist. <i>Option</i> and <i>value</i> are described in above in the pen <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>pen </b><b>delete </b>?<i>penName</i>?...</dt> 
<dd>Deletes the named pens. A pen is not really deleted until it is not longer in use, so it's safe to delete pens mapped to elements.</dd> 
<dt><i>pathName </i><b>pen names </b>?<i>pattern</i>?...</dt> 
<dd>Returns a list of pens matching zero or more patterns. If no <i>pattern</i> argument is give, the names of all pens are returned.</dd>
</dl> <h3>POSTSCRIPT COMPONENT</h3>
<p>The graph can generate encapsulated PostScript output. There are several configuration options you can specify to control how the plot will be generated. You can change the page dimensions and borders. The plot itself can be scaled, centered, or rotated to landscape. The PostScript output can be written directly to a file or returned through the interpreter.</p>
<p>The following postscript operations are available.</p>
<dl> 
<dt><i>pathName </i><b>postscript cget </b><i>option</i></dt> 
<dd>Returns the current value of the postscript option given by <i>option</i>. <i>Option</i> may be any option described below for the postscript <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>postscript configure </b>?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options for PostScript generation. If <i>option</i> isn't specified, a list describing the current postscript options for <i>pathName</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the postscript option <i>option</i> is set to <i>value</i>. The following postscript options are available.</dd>
</dl> <dl> 
<dt><b>-center </b><i>boolean</i></dt> 
<dd>Indicates whether the plot should be centered on the PostScript page. If <i>boolean</i> is false, the plot will be placed in the upper left corner of the page. The default is <b>1</b>.</dd> 
<dt><b>-colormap </b><i>varName</i></dt> 
<dd><i>VarName</i> must be the name of a global array variable that specifies a color mapping from the X color name to PostScript. Each element of <i>varName</i> must consist of PostScript code to set a particular color value (e.g. ``<b>1.0 1.0 0.0 setrgbcolor</b>''). When generating color information in PostScript, the array variable <i>varName</i> is checked if an element of the name as the color exists. If so, it uses its value as the PostScript command to set the color. If this option hasn't been specified, or if there isn't an entry in <i>varName</i> for a given color, then it uses the red, green, and blue intensities from the X color.</dd> 
<dt><b>-colormode </b><i>mode</i></dt> 
<dd>Specifies how to output color information. <i>Mode</i> must be either <b>color</b> (for full color output), <b>gray</b> (convert all colors to their gray-scale equivalents) or <b>mono</b> (convert foreground colors to black and background colors to white). The default mode is <b>color</b>.</dd> 
<dt><b>-fontmap </b><i>varName</i></dt> 
<dd><i>VarName</i> must be the name of a global array variable that specifies a font mapping from the X font name to PostScript. Each element of <i>varName</i> must consist of a Tcl list with one or two elements; the name and point size of a PostScript font. When outputting PostScript commands for a particular font, the array variable <i>varName</i> is checked to see if an element by the specified font exists. If there is such an element, then the font information contained in that element is used in the PostScript output. (If the point size is omitted from the list, the point size of the X font is used). Otherwise the X font is examined in an attempt to guess what PostScript font to use. This works only for fonts whose foundry property is <i>Adobe</i> (such as Times, Helvetica, Courier, etc.). If all of this fails then the font defaults to <b>Helvetica-Bold</b>.</dd> 
<dt><b>-decorations </b><i>boolean</i></dt> 
<dd>Indicates whether PostScript commands to generate color backgrounds and 3-D borders will be output. If <i>boolean</i> is false, the background will be white and no 3-D borders will be generated. The default is <b>1</b>.</dd> 
<dt><b>-height </b><i>pixels</i></dt> 
<dd>Sets the height of the plot. This lets you print the graph with a height different from the one drawn on the screen. If <i>pixels</i> is 0, the height is the same as the widget's height. The default is <b>0</b>.</dd> 
<dt><b>-landscape </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, this specifies the printed area is to be rotated 90 degrees. In non-rotated output the X-axis of the printed area runs along the short dimension of the page (``portrait'' orientation); in rotated output the X-axis runs along the long dimension of the page (``landscape'' orientation). Defaults to <b>0</b>.</dd> 
<dt><b>-maxpect </b><i>boolean</i></dt> 
<dd>Indicates to scale the plot so that it fills the PostScript page. The aspect ratio of the graph is still retained. The default is <b>0</b>.</dd> 
<dt><b>-padx </b><i>pad</i></dt> 
<dd>Sets the horizontal padding for the left and right page borders. The borders are exterior to the plot. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the left border is padded by the first distance and the right border by the second. If <i>pad</i> has just one distance, both the left and right borders are padded evenly. The default is <b>1i</b>.</dd> 
<dt><b>-pady </b><i>pad</i></dt> 
<dd>Sets the vertical padding for the top and bottom page borders. The borders are exterior to the plot. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the top border is padded by the first distance and the bottom border by the second. If <i>pad</i> has just one distance, both the top and bottom borders are padded evenly. The default is <b>1i</b>.</dd> 
<dt><b>-paperheight </b><i>pixels</i></dt> 
<dd>Sets the height of the postscript page. This can be used to select between different page sizes (letter, A4, etc). The default height is <b>11.0i</b>.</dd> 
<dt><b>-paperwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the postscript page. This can be used to select between different page sizes (letter, A4, etc). The default width is <b>8.5i</b>.</dd> 
<dt><b>-width </b><i>pixels</i></dt> 
<dd>Sets the width of the plot. This lets you generate a plot of a width different from that of the widget. If <i>pixels</i> is 0, the width is the same as the widget's width. The default is <b>0</b>.</dd>
</dl>
<p>Postscript configuration options may be also be set by the <b>option</b> command. The resource name and class are <b>postscript</b> and <b>Postscript</b> respectively.</p> <pre>
option add *Graph.postscript.Decorations false
option add *Graph.Postscript.Landscape   true</pre>  <dl> 
<dt><i>pathName </i><b>postscript output </b>?<i>fileName</i>? ?<i>option value</i>?...</dt> 
<dd>Outputs a file of encapsulated PostScript. If a <i>fileName</i> argument isn't present, the command returns the PostScript. If any <i>option-value</i> pairs are present, they set configuration options controlling how the PostScript is generated. <i>Option</i> and <i>value</i> can be anything accepted by the postscript <b>configure</b> operation above.</dd>
</dl> <h3>MARKER COMPONENTS</h3>
<p>Markers are simple drawing procedures used to annotate or highlight areas of the graph. Markers have various types: text strings, bitmaps, images, connected lines, windows, or polygons. They can be associated with a particular element, so that when the element is hidden or un-hidden, so is the marker. By default, markers are the last items drawn, so that data elements will appear in behind them. You can change this by configuring the <b>-under</b> option.</p>
<p>Markers, in contrast to elements, don't affect the scaling of the coordinate axes. They can also have <i>elastic</i> coordinates (specified by <b>-Inf</b> and <b>Inf</b> respectively) that translate into the minimum or maximum limit of the axis. For example, you can place a marker so it always remains in the lower left corner of the plotting area, by using the coordinates <b>-Inf</b>,<b>-Inf</b>.</p>
<p>The following operations are available for markers.</p>
<dl> 
<dt><i>pathName </i><b>marker after </b><i>markerId</i> ?<i>afterId</i>?</dt> 
<dd>Changes the order of the markers, drawing the first marker after the second. If no second <i>afterId</i> argument is specified, the marker is placed at the end of the display list. This command can be used to control how markers are displayed since markers are drawn in the order of this display list.</dd> 
<dt><i>pathName </i><b>marker before </b><i>markerId</i> ?<i>beforeId</i>?</dt> 
<dd>Changes the order of the markers, drawing the first marker before the second. If no second <i>beforeId</i> argument is specified, the marker is placed at the beginning of the display list. This command can be used to control how markers are displayed since markers are drawn in the order of this display list.</dd> 
<dt><i>pathName </i><b>marker bind </b><i>tagName</i> ?<i>sequence</i>? ?<i>command</i>?</dt> 
<dd>Associates <i>command</i> with <i>tagName</i> such that whenever the event sequence given by <i>sequence</i> occurs for a marker with this tag, <i>command</i> will be invoked. The syntax is similar to the <b>bind</b> command except that it operates on graph markers, rather than widgets. See the <b>bind</b> manual entry for complete details on <i>sequence</i> and the substitutions performed on <i>command</i> before invoking it. <p>If all arguments are specified then a new binding is created, replacing any existing binding for the same <i>sequence</i> and <i>tagName</i>. If the first character of <i>command</i> is <b>+</b> then <i>command</i> augments an existing binding rather than replacing it. If no <i>command</i> argument is provided then the command currently associated with <i>tagName</i> and <i>sequence</i> (it's an error occurs if there's no such binding) is returned. If both <i>command</i> and <i>sequence</i> are missing then a list of all the event sequences for which bindings have been defined for <i>tagName</i>.</p> </dd> 
<dt><i>pathName </i><b>marker cget </b><i>option</i></dt> 
<dd>Returns the current value of the marker configuration option given by <i>option</i>. <i>Option</i> may be any option described below in the <b>configure</b> operation.</dd> 
<dt><i>pathName </i><b>marker configure </b><i>markerId</i> ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options for markers. If <i>option</i> isn't specified, a list describing the current options for <i>markerId</i> is returned. If <i>option</i> is specified, but not <i>value</i>, then a list describing <i>option</i> is returned. If one or more <i>option</i> and <i>value</i> pairs are specified, then for each pair, the marker option <i>option</i> is set to <i>value</i>. <p>The following options are valid for all markers. Each type of marker also has its own type-specific options. They are described in the sections below.</p> </dd>
</dl> <dl> 
<dt><b>-bindtags </b><i>tagList</i></dt> 
<dd>Specifies the binding tags for the marker. <i>TagList</i> is a list of binding tag names. The tags and their order will determine how events for markers are handled. Each tag in the list matching the current event sequence will have its Tcl command executed. Implicitly the name of the marker is always the first tag in the list. The default value is <b>all</b>.</dd> 
<dt><b>-coords </b><i>coordList</i></dt> 
<dd>Specifies the coordinates of the marker. <i>CoordList</i> is a list of graph coordinates. The number of coordinates required is dependent on the type of marker. Text, image, and window markers need only two coordinates (an X-Y coordinate). Bitmap markers can take either two or four coordinates (if four, they represent the corners of the bitmap). Line markers need at least four coordinates, polygons at least six. If <i>coordList</i> is <b>&quot;&quot;</b>, the marker will not be displayed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-element </b><i>elemName</i></dt> 
<dd>Links the marker with the element <i>elemName</i>. The marker is drawn only if the element is also currently displayed (see the element's <b>show</b> operation). If <i>elemName</i> is <b>&quot;&quot;</b>, the marker is always drawn. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>Indicates whether the marker is drawn. If <i>boolean</i> is true, the marker is not drawn. The default is <b>no</b>.</dd> 
<dt><b>-mapx </b><i>xAxis</i></dt> 
<dd>Specifies the X-axis to map the marker's X-coordinates onto. <i>XAxis</i> must the name of an axis. The default is <b>x</b>.</dd> 
<dt><b>-mapy </b><i>yAxis</i></dt> 
<dd>Specifies the Y-axis to map the marker's Y-coordinates onto. <i>YAxis</i> must the name of an axis. The default is <b>y</b>.</dd> 
<dt><b>-name </b><i>markerId</i></dt> 
<dd>Changes the identifier for the marker. The identifier <i>markerId</i> can not already be used by another marker. If this option isn't specified, the marker's name is uniquely generated.</dd> 
<dt><b>-under </b><i>boolean</i></dt> 
<dd>Indicates whether the marker is drawn below/above data elements. If <i>boolean</i> is true, the marker is be drawn underneath the data element symbols and lines. Otherwise, the marker is drawn on top of the element. The default is <b>0</b>.</dd> 
<dt><b>-xoffset </b><i>pixels</i></dt> 
<dd>Specifies a screen distance to offset the marker horizontally. <i>Pixels</i> is a valid screen distance, such as <b>2</b> or <b>1.2i</b>. The default is <b>0</b>.</dd> 
<dt><b>-yoffset </b><i>pixels</i></dt> 
<dd>Specifies a screen distance to offset the markers vertically. <i>Pixels</i> is a valid screen distance, such as <b>2</b> or <b>1.2i</b>. The default is <b>0</b>.</dd>
</dl>
<p>Marker configuration options may also be set by the <b>option</b> command. The resource class is either <b>BitmapMarker</b>, <b>ImageMarker</b>, <b>LineMarker</b>, <b>PolygonMarker</b>, <b>TextMarker</b>, or <b>WindowMarker</b>, depending on the type of marker. The resource name is the name of the marker.</p> <pre>
option add *Graph.TextMarker.Foreground white
option add *Graph.BitmapMarker.Foreground white
option add *Graph.m1.Background     blue</pre>  <dl> 
<dt><i>pathName </i><b>marker create </b><i>type</i> ?<i>option value</i>?...</dt> 
<dd>Creates a marker of the selected type. <i>Type</i> may be either <b>text</b>, <b>line</b>, <b>bitmap</b>, <b>image</b>, <b>polygon</b>, or <b>window</b>. This command returns the marker identifier, used as the <i>markerId</i> argument in the other marker-related commands. If the <b>-name</b> option is used, this overrides the normal marker identifier. If the name provided is already used for another marker, the new marker will replace the old.</dd> 
<dt><i>pathName </i><b>marker delete</b> ?<i>name</i>?...</dt> 
<dd>Removes one of more markers. The graph will automatically be redrawn without the marker..</dd> 
<dt><i>pathName </i><b>marker exists </b><i>markerId</i></dt> 
<dd>Returns <b>1</b> if the marker <i>markerId</i> exists and <b>0</b> otherwise.</dd> 
<dt><i>pathName </i><b>marker names</b> ?<i>pattern</i>?</dt> 
<dd>Returns the names of all the markers that currently exist. If <i>pattern</i> is supplied, only those markers whose names match it will be returned.</dd> 
<dt><i>pathName </i><b>marker type </b><i>markerId</i></dt> 
<dd>Returns the type of the marker given by <i>markerId</i>, such as <b>line</b> or <b>text</b>. If <i>markerId</i> is not a valid a marker identifier, <b>&quot;&quot;</b> is returned.</dd>
</dl> <h3>BITMAP MARKERS</h3>
<p>A bitmap marker displays a bitmap. The size of the bitmap is controlled by the number of coordinates specified. If two coordinates, they specify the position of the top-left corner of the bitmap. The bitmap retains its normal width and height. If four coordinates, the first and second pairs of coordinates represent the corners of the bitmap. The bitmap will be stretched or reduced as necessary to fit into the bounding rectangle.</p>
<p>Bitmap markers are created with the marker's <b>create</b> operation in the form:</p> <pre><i>pathName </i><b>marker create bitmap </b>?<i>option value</i>?...</pre> <p>There may be many <i>option</i>-<i>value</i> pairs, each sets a configuration options for the marker. These same <i>option</i>-<i>value</i> pairs may be used with the marker's <b>configure</b> operation.</p>
<p>The following options are specific to bitmap markers:</p>
<dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Same as the <b>-fill</b> option.</dd> 
<dt><b>-bitmap </b><i>bitmap</i></dt> 
<dd>Specifies the bitmap to be displayed. If <i>bitmap</i> is <b>&quot;&quot;</b>, the marker will not be displayed. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-fill </b><i>color</i></dt> 
<dd>Sets the background color of the bitmap. If <i>color</i> is the empty string, no background will be transparent. The default background color is <b>&quot;&quot;</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Same as the <b>-outline</b> option.</dd> 
<dt><b>-mask </b><i>mask</i></dt> 
<dd>Specifies a mask for the bitmap to be displayed. This mask is a bitmap itself, denoting the pixels that are transparent. If <i>mask</i> is <b>&quot;&quot;</b>, all pixels of the bitmap will be drawn. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-outline </b><i>color</i></dt> 
<dd>Sets the foreground color of the bitmap. The default value is <b>black</b>.</dd> 
<dt><b>-rotate </b><i>theta</i></dt> 
<dd>Sets the rotation of the bitmap. <i>Theta</i> is a real number representing the angle of rotation in degrees. The marker is first rotated and then placed according to its anchor position. The default rotation is <b>0.0</b>.</dd>
</dl> <h3>IMAGE MARKERS</h3>
<p>A image marker displays an image. Image markers are created with the marker's <b>create</b> operation in the form:</p> <pre><i>pathName </i><b>marker create image </b>?<i>option value</i>?...</pre> <p>There may be many <i>option</i>-<i>value</i> pairs, each sets a configuration option for the marker. These same <i>option</i>-<i>value</i> pairs may be used with the marker's <b>configure</b> operation.</p>
<p>The following options are specific to image markers:</p>
<dl> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd><i>Anchor</i> tells how to position the image relative to the positioning point for the image. For example, if <i>anchor</i> is <b>center</b> then the image is centered on the point; if <i>anchor</i> is <b>n</b> then the image will be drawn such that the top center point of the rectangular region occupied by the image will be at the positioning point. This option defaults to <b>center</b>.</dd> 
<dt><b>-image </b><i>image</i></dt> 
<dd>Specifies the image to be drawn. If <i>image</i> is <b>&quot;&quot;</b>, the marker will not be drawn. The default is <b>&quot;&quot;</b>.</dd>
</dl> <h3>LINE MARKERS</h3>
<p>A line marker displays one or more connected line segments. Line markers are created with marker's <b>create</b> operation in the form:</p> <pre><i>pathName </i><b>marker create line </b>?<i>option value</i>?...</pre> <p>There may be many <i>option</i>-<i>value</i> pairs, each sets a configuration option for the marker. These same <i>option</i>-<i>value</i> pairs may be used with the marker's <b>configure</b> operation.</p>
<p>The following options are specific to line markers:</p>
<dl> 
<dt><b>-dashes </b><i>dashList</i></dt> 
<dd>Sets the dash style of the line. <i>DashList</i> is a list of up to 11 numbers that alternately represent the lengths of the dashes and gaps on the line. Each number must be between 1 and 255. If <i>dashList</i> is <b>&quot;&quot;</b>, the marker line will be solid.</dd> 
<dt><b>-fill </b><i>color</i></dt> 
<dd>Sets the background color of the line. This color is used with striped lines (see the <b>-fdashes</b> option). If <i>color</i> is the empty string, no background color is drawn (the line will be dashed, not striped). The default background color is <b>&quot;&quot;</b>.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Sets the width of the lines. The default width is <b>0</b>.</dd> 
<dt><b>-outline </b><i>color</i></dt> 
<dd>Sets the foreground color of the line. The default value is <b>black</b>.</dd> 
<dt><b>-stipple </b><i>bitmap</i></dt> 
<dd>Specifies a stipple pattern used to draw the line, rather than a solid line. <i>Bitmap</i> specifies a bitmap to use as the stipple pattern. If <i>bitmap</i> is <b>&quot;&quot;</b>, then the line is drawn in a solid fashion. The default is <b>&quot;&quot;</b>.</dd>
</dl> <h3>POLYGON MARKERS</h3>
<p>A polygon marker displays a closed region described as two or more connected line segments. It is assumed the first and last points are connected. Polygon markers are created using the marker <b>create</b> operation in the form:</p> <pre><i>pathName </i><b>marker create polygon </b>?<i>option value</i>?...</pre> <p>There may be many <i>option</i>-<i>value</i> pairs, each sets a configuration option for the marker. These same <i>option</i>-<i>value</i> pairs may be used with the <b>marker configure</b> command to change the marker's configuration. The following options are supported for polygon markers:</p>
<dl> 
<dt><b>-dashes </b><i>dashList</i></dt> 
<dd>Sets the dash style of the outline of the polygon. <i>DashList</i> is a list of up to 11 numbers that alternately represent the lengths of the dashes and gaps on the outline. Each number must be between 1 and 255. If <i>dashList</i> is <b>&quot;&quot;</b>, the outline will be a solid line.</dd> 
<dt><b>-fill </b><i>color</i></dt> 
<dd>Sets the fill color of the polygon. If <i>color</i> is <b>&quot;&quot;</b>, then the interior of the polygon is transparent. The default is <b>white</b>.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Sets the width of the outline of the polygon. If <i>pixels</i> is zero, no outline is drawn. The default is <b>0</b>.</dd> 
<dt><b>-outline </b><i>color</i></dt> 
<dd>Sets the color of the outline of the polygon. If the polygon is stippled (see the <b>-stipple</b> option), then this represents the foreground color of the stipple. The default is <b>black</b>.</dd> 
<dt><b>-stipple </b><i>bitmap</i></dt> 
<dd>Specifies that the polygon should be drawn with a stippled pattern rather than a solid color. <i>Bitmap</i> specifies a bitmap to use as the stipple pattern. If <i>bitmap</i> is <b>&quot;&quot;</b>, then the polygon is filled with a solid color (if the <b>-fill</b> option is set). The default is <b>&quot;&quot;</b>.</dd>
</dl> <h3>TEXT MARKERS</h3>
<p>A text marker displays a string of characters on one or more lines of text. Embedded newlines cause line breaks. They may be used to annotate regions of the graph. Text markers are created with the <b>create</b> operation in the form:</p> <pre><i>pathName </i><b>marker create text </b>?<i>option value</i>?...</pre> <p>There may be many <i>option</i>-<i>value</i> pairs, each sets a configuration option for the text marker. These same <i>option</i>-<i>value</i> pairs may be used with the marker's <b>configure</b> operation.</p>
<p>The following options are specific to text markers:</p>
<dl> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd><i>Anchor</i> tells how to position the text relative to the positioning point for the text. For example, if <i>anchor</i> is <b>center</b> then the text is centered on the point; if <i>anchor</i> is <b>n</b> then the text will be drawn such that the top center point of the rectangular region occupied by the text will be at the positioning point. This default is <b>center</b>.</dd> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Same as the <b>-fill</b> option.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd>Specifies the font of the text. The default is <b>*-Helvetica-Bold-R-Normal-*-120-*</b>.</dd> 
<dt><b>-fill </b><i>color</i></dt> 
<dd>Sets the background color of the text. If <i>color</i> is the empty string, no background will be transparent. The default background color is <b>&quot;&quot;</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Same as the <b>-outline</b> option.</dd> 
<dt><b>-justify </b><i>justify</i></dt> 
<dd>Specifies how the text should be justified. This matters only when the marker contains more than one line of text. <i>Justify</i> must be <b>left</b>, <b>right</b>, or <b>center</b>. The default is <b>center</b>.</dd> 
<dt><b>-outline </b><i>color</i></dt> 
<dd>Sets the color of the text. The default value is <b>black</b>.</dd> 
<dt><b>-padx </b><i>pad</i></dt> 
<dd>Sets the padding to the left and right exteriors of the text. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the left side of the text is padded by the first distance and the right side by the second. If <i>pad</i> has just one distance, both the left and right sides are padded evenly. The default is <b>4</b>.</dd> 
<dt><b>-pady </b><i>pad</i></dt> 
<dd>Sets the padding above and below the text. <i>Pad</i> can be a list of one or two screen distances. If <i>pad</i> has two elements, the area above the text is padded by the first distance and the area below by the second. If <i>pad</i> is just one distance, both the top and bottom areas are padded evenly. The default is <b>4</b>.</dd> 
<dt><b>-rotate </b><i>theta</i></dt> 
<dd>Specifies the number of degrees to rotate the text. <i>Theta</i> is a real number representing the angle of rotation. The marker is first rotated along its center and is then drawn according to its anchor position. The default is <b>0.0</b>.</dd> 
<dt><b>-text </b><i>text</i></dt> 
<dd>Specifies the text of the marker. The exact way the text is displayed may be affected by other options such as <b>-anchor</b> or <b>-rotate</b>.</dd>
</dl> <h3>WINDOW MARKERS</h3>
<p>A window marker displays a widget at a given position. Window markers are created with the marker's <b>create</b> operation in the form:</p> <pre><i>pathName </i><b>marker create window </b>?<i>option value</i>?...</pre> <p>There may be many <i>option</i>-<i>value</i> pairs, each sets a configuration option for the marker. These same <i>option</i>-<i>value</i> pairs may be used with the marker's <b>configure</b> command.</p>
<p>The following options are specific to window markers:</p>
<dl> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd><i>Anchor</i> tells how to position the widget relative to the positioning point for the widget. For example, if <i>anchor</i> is <b>center</b> then the widget is centered on the point; if <i>anchor</i> is <b>n</b> then the widget will be displayed such that the top center point of the rectangular region occupied by the widget will be at the positioning point. This option defaults to <b>center</b>.</dd> 
<dt><b>-height </b><i>pixels</i></dt> 
<dd>Specifies the height to assign to the marker's window. If this option isn't specified, or if it is specified as <b>&quot;&quot;</b>, then the window is given whatever height the widget requests internally.</dd> 
<dt><b>-width </b><i>pixels</i></dt> 
<dd>Specifies the width to assign to the marker's window. If this option isn't specified, or if it is specified as <b>&quot;&quot;</b>, then the window is given whatever width the widget requests internally.</dd> 
<dt><b>-window </b><i>pathName</i></dt> 
<dd>Specifies the widget to be managed by the graph. <i>PathName</i> must be a child of the <b>graph</b> widget.</dd>
</dl> <h2>GRAPH COMPONENT BINDINGS</h2>
<p>Specific graph components, such as elements, markers and legend entries, can have a command trigger when event occurs in them, much like canvas items in Tk's canvas widget. Not all event sequences are valid. The only binding events that may be specified are those related to the mouse and keyboard (such as <b>Enter</b>, <b>Leave</b>, <b>ButtonPress</b>, <b>Motion</b>, and <b>KeyPress</b>).</p>
<p>Only one element or marker can be picked during an event. This means, that if the mouse is directly over both an element and a marker, only the uppermost component is selected. This isn't true for legend entries. Both a legend entry and an element (or marker) binding commands will be invoked if both items are picked.</p>
<p>It is possible for multiple bindings to match a particular event. This could occur, for example, if one binding is associated with the element name and another is associated with one of the element's tags (see the <b>-bindtags</b> option). When this occurs, all of the matching bindings are invoked. A binding associated with the element name is invoked first, followed by one binding for each of the element's bindtags. If there are multiple matching bindings for a single tag, then only the most specific binding is invoked. A continue command in a binding script terminates that script, and a break command terminates that script and skips any remaining scripts for the event, just as for the bind command.</p>
<p>The <b>-bindtags</b> option for these components controls addition tag names which can be matched. Implicitly elements and markers always have tags matching their names. Setting the value of the <b>-bindtags</b> option doesn't change this.</p> <h2>C LANGUAGE API</h2>
<p>You can manipulate data elements from the C language. There may be situations where it is too expensive to translate the data values from ASCII strings. Or you might want to read data in a special file format.</p>
<p>Data can manipulated from the C language using BLT vectors. You specify the X-Y data coordinates of an element as vectors and manipulate the vector from C. The graph will be redrawn automatically after the vectors are updated.</p>
<p>From Tcl, create the vectors and configure the element to use them.</p> <pre>
vector X Y
.g element configure line1 -xdata X -ydata Y</pre> <p>To set data points from C, you pass the values as arrays of doubles using the <b>Blt_ResetVector</b> call. The vector is reset with the new data and at the next idle point (when Tk re-enters its event loop), the graph will be redrawn automatically.</p> <pre>
#include &lt;tcl.h&gt;
#include &lt;blt.h&gt;
register int i;
Blt_Vector *xVec, *yVec;
double x[50], y[50];
/* Get the BLT vectors &quot;X&quot; and &quot;Y&quot; (created above from Tcl) */
if ((Blt_GetVector(interp, &quot;X&quot;, &amp;xVec) != TCL_OK) ||
    (Blt_GetVector(interp, &quot;Y&quot;, &amp;yVec) != TCL_OK)) {
    return TCL_ERROR;
}
for (i = 0; i &lt; 50; i++) {
    x[i] = i * 0.02;
    y[i] = sin(x[i]);
}	
/* Put the data into BLT vectors */
if ((Blt_ResetVector(xVec, x, 50, 50, TCL_VOLATILE) != TCL_OK) ||
    (Blt_ResetVector(yVec, y, 50, 50, TCL_VOLATILE) != TCL_OK)) {
   return TCL_ERROR;
}</pre> <p>See the <b>vector</b> manual page for more details.</p> <h2>SPEED TIPS</h2>
<p>There may be cases where the graph needs to be drawn and updated as quickly as possible. If drawing speed becomes a big problem, here are a few tips to speed up displays.</p>
<dl> 
<dt>•</dt> 
<dd>Try to minimize the number of data points. The more data points the looked at, the more work the graph must do.</dd> 
<dt>•</dt> 
<dd>If your data is generated as floating point values, the time required to convert the data values to and from ASCII strings can be significant, especially when there any many data points. You can avoid the redundant string-to-decimal conversions using the C API to BLT vectors.</dd> 
<dt>•</dt> 
<dd>Data elements without symbols are drawn faster than with symbols. Set the data element's <b>-symbol</b> option to <b>none</b>. If you need to draw symbols, try using the simple symbols such as <b>splus</b> and <b>scross</b>.</dd> 
<dt>•</dt> 
<dd>Don't stipple or dash the element. Solid lines are much faster.</dd> 
<dt>•</dt> 
<dd>If you update data elements frequently, try turning off the widget's <b>-bufferelements</b> option. When the graph is first displayed, it draws data elements into an internal pixmap. The pixmap acts as a cache, so that when the graph needs to be redrawn again, and the data elements or coordinate axes haven't changed, the pixmap is simply copied to the screen. This is especially useful when you are using markers to highlight points and regions on the graph. But if the graph is updated frequently, changing either the element data or coordinate axes, the buffering becomes redundant.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Auto-scale routines do not use requested min/max limits as boundaries when the axis is logarithmically scaled.</p>
<p>The PostScript output generated for polygons with more than 1500 points may exceed the limits of some printers (See PostScript Language Reference Manual, page 568). The work-around is to break the polygon into separate pieces.</p> <h2>KEYWORDS</h2>
<p>graph, widget</p>

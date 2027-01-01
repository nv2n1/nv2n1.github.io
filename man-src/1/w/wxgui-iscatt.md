---
title: "wxGUI.iscatt(1)"
name: "wxgui-iscatt"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wxgui-iscatt/"
description: "wxGUI.iscatt – Interactive Scatter Plot Tool allows analyzing group of raster maps."
---

<h2>KEYWORDS</h2>
<p>display, GUI, imagery, scatterplot, plot</p> <h2>DESCRIPTION</h2>
<p><b>Interactive Scatter Plot Tool</b> allows analyzing group of raster maps. The tool is integrated into <i></i> <i>Supervised Classification Tool</i> (see the screen shot below). Also it is possible to launch it from Map Display Window (Analyze map → Interactive Scatter Plot Tool). The main idea of the tool is that everything is linked together (scatter plots together and mapwindow with the scatter plots). The main feature of the tool is the interactivity, which allows user to:</p> <ul> <li>work with multiple plots, which represents multiple raster bands combinations,</li> <li>highlight plotted points in open scatter plots according to currently chosen pixels for classes by it’s training areas (supported only in <i>Supervised Classification Tool</i>),</li> <li>be able to define areas in plots and the tool will highlight pixels in map display window and corresponding points in other plots,</li> <li>plot of confidence ellipses.</li>
</ul> <h2>TOOL CONTROLS LAYOUT</h2>
<p>If editing mode is activated (the green polygon tool in toolbar), the areas which were selected in the scatter plots are highlighted. In the image you can see this area for scatter plot of bands B_6, B_7 inside the ellipse. Opacity and color of the selected area can be set in settings. The area corresponds to the active class (in this case clouds). Selected areas are subset of areas, which belongs to the category.</p>
<p>In the editing mode it is possible to select certain area by the polygon, which can be created and edited by tools in editing toolbar. After the area is selected, we can include or exclude it into active category by clicking on the first (plus) respectively second (minus) tool in the editing toolbar. In mapwindow corresponding pixels are shown by the class raster representing selected areas in scatter plots. In this case we can see clouds class raster (blue), forest class raster (green) and water class raster (red).</p> <h2>NOTES</h2>
<p>The tool can analyze only integer (CELL) rasters. It works with 8 bit range smoothly. The tool is capable of processing data up to 12 bit range, however it is not recommended open many scatter plots in 12/11 bit mode. It could require significant amount of memory and plot rendering time can be longer. Analyzing of raster data with higher range is not recommended. The raster range can be lowered using <i>r.rescale</i>.</p> <h2>KNOWN ISSUES</h2>
<p>Selection of areas in mapwindow is currently supported only if the tool was launched from <i>Supervised Classification Tool</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>wxGUI,</i> <i>wxGUI components,</i> <i>r.rescale</i> <i></i></p>
<p>See also the user wiki page.</p> <h2>AUTHOR</h2>
<p>Stepan Turek, Google Summer of Code 2013 (mentor: Martin Landa)</p> <h2>SOURCE CODE</h2>
<p>Available at: wxGUI Interactive Scatter Plot Tool source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Wxgui index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>

---
title: "plplot(3)"
name: "plplot"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plplot/"
description: "PLplot – Advanced 2D and 3D scientific plotting library"
---

<p>PLplot – Advanced 2D and 3D scientific plotting library</p> <h2>DESCRIPTION</h2>
<p>Available API man pages:</p>

<dl> 
<dt><b>pl_setcontlabelformat</b>: Set format of numerical label for contours</dt> 
 
<dt><b>pl_setcontlabelparam</b>: Set parameters of contour labelling other than format of numerical label</dt> 
 
<dt><b>pladv</b>: Advance the (sub-)page</dt> 
 
<dt><b>plarc</b>: Draw a circular or elliptical arc</dt> 
 
<dt><b>plaxes</b>: Draw a box with axes, etc. with arbitrary origin</dt> 
 
<dt><b>plbin</b>: Plot a histogram from binned data</dt> 
 
<dt><b>plbop</b>: Begin a new page</dt> 
 
<dt><b>plbox</b>: Draw a box with axes, etc</dt> 
 
<dt><b>plbox3</b>: Draw a box with axes, etc, in 3-d</dt> 
 
<dt><b>plbtime</b>: Calculate broken-down time from continuous time for the current stream</dt> 
 
<dt><b>plcalc_world</b>: Calculate world coordinates and corresponding window index from relative device coordinates</dt> 
 
<dt><b>plclear</b>: Clear current (sub)page</dt> 
 
<dt><b>plcol0</b>: Set color, cmap0</dt> 
 
<dt><b>plcol1</b>: Set color, cmap1</dt> 
 
<dt><b>plcolorbar</b>: Plot color bar for image, shade or gradient plots</dt> 
 
<dt><b>plconfigtime</b>: Configure the transformation between continuous and broken-down time for the current stream</dt> 
 
<dt><b>plcont</b>: Contour plot</dt> 
 
<dt><b>plcpstrm</b>: Copy state parameters from the reference stream to the current stream</dt> 
 
<dt><b>plctime</b>: Calculate continuous time from broken-down time for the current stream</dt> 
 
<dt><b>plend</b>: End plotting session</dt> 
 
<dt><b>plend1</b>: End plotting session for current stream</dt> 
 
<dt><b>plenv0</b>: Same as <b>plenv</b>(3plplot) but if in multiplot mode does not advance the subpage, instead clears it</dt> 
 
<dt><b>plenv</b>: Set up standard window and draw box</dt> 
 
<dt><b>pleop</b>: Eject current page</dt> 
 
<dt><b>plerrx</b>: Draw error bars in x direction</dt> 
 
<dt><b>plerry</b>: Draw error bars in the y direction</dt> 
 
<dt><b>plfamadv</b>: Advance to the next family file on the next new page</dt> 
 
<dt><b>plfill</b>: Draw filled polygon</dt> 
 
<dt><b>plfill3</b>: Draw filled polygon in 3D</dt> 
 
<dt><b>plflush</b>: Flushes the output stream</dt> 
 
<dt><b>plfont</b>: Set font</dt> 
 
<dt><b>plfontld</b>: Load Hershey fonts</dt> 
 
<dt><b>plGetCursor</b>: Wait for graphics input event and translate to world coordinates.</dt> 
 
<dt><b>plgchr</b>: Get character default height and current (scaled) height</dt> 
 
<dt><b>plgcmap1_range</b>: Get the cmap1 argument range for continuous color plots</dt> 
 
<dt><b>plgcol0</b>: Returns 8-bit RGB values for given color index from cmap0</dt> 
 
<dt><b>plgcol0a</b>: Returns 8-bit RGB values and PLFLT alpha transparency value for given color index from cmap0</dt> 
 
<dt><b>plgcolbg</b>: Returns the background color (cmap0[0]) by 8-bit RGB value</dt> 
 
<dt><b>plgcolbga</b>: Returns the background color (cmap0[0]) by 8-bit RGB value and PLFLT alpha transparency value</dt> 
 
<dt><b>plgcompression</b>: Get the current device-compression setting</dt> 
 
<dt><b>plgdev</b>: Get the current device (keyword) name</dt> 
 
<dt><b>plgdidev</b>: Get parameters that define current device-space window</dt> 
 
<dt><b>plgdiori</b>: Get plot orientation</dt> 
 
<dt><b>plgdiplt</b>: Get parameters that define current plot-space window</dt> 
 
<dt><b>plgdrawmode</b>: Get drawing mode (depends on</dt> 
<dd>device support!)</dd> 
<dt><b>plgfam</b>: Get family file parameters</dt> 
 
<dt><b>plgfci</b>: Get FCI (font characterization integer)</dt> 
 
<dt><b>plgfnam</b>: Get output file name</dt> 
 
<dt><b>plgfont</b>: Get family, style and weight of the current font</dt> 
 
<dt><b>plglevel</b>: Get the (current) run level</dt> 
 
<dt><b>plgpage</b>: Get page parameters</dt> 
 
<dt><b>plgra</b>: Switch to graphics screen</dt> 
 
<dt><b>plgradient</b>: Draw linear gradient inside polygon</dt> 
 
<dt><b>plgriddata</b>: Grid data from irregularly sampled data</dt> 
 
<dt><b>plgspa</b>: Get current subpage parameters</dt> 
 
<dt><b>plgstrm</b>: Get current stream number</dt> 
 
<dt><b>plgver</b>: Get the current library version number</dt> 
 
<dt><b>plgvpd</b>: Get viewport limits in normalized device coordinates</dt> 
 
<dt><b>plgvpw</b>: Get viewport limits in world coordinates</dt> 
 
<dt><b>plgxax</b>: Get x axis parameters</dt> 
 
<dt><b>plgyax</b>: Get y axis parameters</dt> 
 
<dt><b>plgzax</b>: Get z axis parameters</dt> 
 
<dt><b>plhist</b>: Plot a histogram from unbinned data</dt> 
 
<dt><b>plhlsrgb</b>: Convert HLS color to RGB</dt> 
 
<dt><b>plimagefr</b>: Plot a 2D matrix using cmap1</dt> 
 
<dt><b>plimage</b>: Plot a 2D matrix using cmap1 with automatic color adjustment</dt> 
 
<dt><b>plinit</b>: Initialize PLplot</dt> 
 
<dt><b>pljoin</b>: Draw a line between two points</dt> 
 
<dt><b>pllab</b>: Simple routine to write labels</dt> 
 
<dt><b>pllegend</b>: Plot legend using discretely annotated filled boxes, lines, and/or lines of symbols</dt> 
 
<dt><b>pllightsource</b>: Sets the 3D position of the light source</dt> 
 
<dt><b>plline</b>: Draw a line</dt> 
 
<dt><b>plline3</b>: Draw a line in 3 space</dt> 
 
<dt><b>pllsty</b>: Select line style</dt> 
 
<dt><b>plmap</b>: Plot continental outline or shapefile data in world coordinates</dt> 
 
<dt><b>plmapfill</b>: Plot all or a subset of Shapefile data, filling the polygons</dt> 
 
<dt><b>plmapline</b>: Plot all or a subset of Shapefile data using lines in world coordinates</dt> 
 
<dt><b>plmapstring</b>: Plot all or a subset of Shapefile data using strings or points in world coordinates</dt> 
 
<dt><b>plmaptex</b>: Draw text at points defined by Shapefile data in world coordinates</dt> 
 
<dt><b>plmeridians</b>: Plot latitude and longitude lines</dt> 
 
<dt><b>plmesh</b>: Plot surface mesh</dt> 
 
<dt><b>plmeshc</b>: Magnitude colored plot surface mesh with contour</dt> 
 
<dt><b>plmkstrm</b>: Creates a new stream and makes it the default</dt> 
 
<dt><b>plmtex</b>: Write text relative to viewport boundaries</dt> 
 
<dt><b>plmtex3</b>: Write text relative to viewport boundaries in 3D plots</dt> 
 
<dt><b>plot3d</b>: Plot 3-d surface plot</dt> 
 
<dt><b>plot3dc</b>: Magnitude colored plot surface with contour</dt> 
 
<dt><b>plot3dcl</b>: Magnitude colored plot surface with contour for z[x][y] with y index limits</dt> 
 
<dt><b>plparseopts</b>: Parse command-line arguments</dt> 
 
<dt><b>plpat</b>: Set area line fill pattern</dt> 
 
<dt><b>plpath</b>: Draw a line between two points, accounting for coordinate transforms</dt> 
 
<dt><b>plpoin</b>: Plot a glyph at the specified points</dt> 
 
<dt><b>plpoin3</b>: Plot a glyph at the specified 3D points</dt> 
 
<dt><b>plpoly3</b>: Draw a polygon in 3 space</dt> 
 
<dt><b>plprec</b>: Set precision in numeric labels</dt> 
 
<dt><b>plpsty</b>: Select area fill pattern</dt> 
 
<dt><b>plptex</b>: Write text inside the viewport</dt> 
 
<dt><b>plptex3</b>: Write text inside the viewport of a 3D plot</dt> 
 
<dt><b>plrandd</b>: Random number generator returning a real random number in the range [0,1]</dt> 
 
<dt><b>plreplot</b>: Replays contents of plot buffer to current device/file</dt> 
 
<dt><b>plrgbhls</b>: Convert RGB color to HLS</dt> 
 
<dt><b>plschr</b>: Set character size</dt> 
 
<dt><b>plscmap0</b>: Set cmap0 colors by 8-bit RGB values</dt> 
 
<dt><b>plscmap0a</b>: Set cmap0 colors by 8-bit RGB values and PLFLT alpha transparency value</dt> 
 
<dt><b>plscmap0n</b>: Set number of colors in cmap0</dt> 
 
<dt><b>plscmap1_range</b>: Set the cmap1 argument range for continuous color plots</dt> 
 
<dt><b>plscmap1</b>: Set opaque RGB cmap1 colors values</dt> 
 
<dt><b>plscmap1a</b>: Set semitransparent cmap1 RGBA colors.</dt> 
 
<dt><b>plscmap1l</b>: Set cmap1 colors using a piece-wise linear relationship</dt> 
 
<dt><b>plscmap1la</b>: Set cmap1 colors and alpha transparency using a piece-wise linear relationship</dt> 
 
<dt><b>plscmap1n</b>: Set number of colors in cmap1</dt> 
 
<dt><b>plscol0</b>: Set 8-bit RGB values for given cmap0 color index</dt> 
 
<dt><b>plscol0a</b>: Set 8-bit RGB values and PLFLT alpha transparency value for given cmap0 color index</dt> 
 
<dt><b>plscolbg</b>: Set the background color by 8-bit RGB value</dt> 
 
<dt><b>plscolbga</b>: Set the background color by 8-bit RGB value and PLFLT alpha transparency value.</dt> 
 
<dt><b>plscolor</b>: Used to globally turn color output on/off</dt> 
 
<dt><b>plscompression</b>: Set device-compression level</dt> 
 
<dt><b>plsdev</b>: Set the device (keyword) name</dt> 
 
<dt><b>plsdidev</b>: Set parameters that define current device-space window</dt> 
 
<dt><b>plsdimap</b>: Set up transformation from metafile coordinates</dt> 
 
<dt><b>plsdiori</b>: Set plot orientation</dt> 
 
<dt><b>plsdiplt</b>: Set parameters that define current plot-space window</dt> 
 
<dt><b>plsdiplz</b>: Set parameters incrementally (zoom mode) that define current plot-space window</dt> 
 
<dt><b>plsdrawmode</b>: Set drawing mode (depends on device support!)</dt> 
 
<dt><b>plseed</b>: Set seed for internal random number generator.</dt> 
 
<dt><b>plsesc</b>: Set the escape character for text strings</dt> 
 
<dt><b>plsetopt</b>: Set any command-line option</dt> 
 
<dt><b>plsfam</b>: Set family file parameters</dt> 
 
<dt><b>plsfci</b>: Set FCI (font characterization integer)</dt> 
 
<dt><b>plsfnam</b>: Set output file name</dt> 
 
<dt><b>plsfont</b>: Set family, style and weight of the current font</dt> 
 
<dt><b>plshades</b>: Shade regions on the basis of value</dt> 
 
<dt><b>plshade</b>: Shade individual region on the basis of value</dt> 
 
<dt><b>plslabelfunc</b>: Assign a function to use for generating custom axis labels</dt> 
 
<dt><b>plsmaj</b>: Set length of major ticks</dt> 
 
<dt><b>plsmem</b>: Set the memory area to be plotted (RGB)</dt> 
 
<dt><b>plsmema</b>: Set the memory area to be plotted (RGBA)</dt> 
 
<dt><b>plsmin</b>: Set length of minor ticks</dt> 
 
<dt><b>plsori</b>: Set orientation</dt> 
 
<dt><b>plspage</b>: Set page parameters</dt> 
 
<dt><b>plspal0</b>: Set the cmap0 palette using the specified cmap0*.pal format file</dt> 
 
<dt><b>plspal1</b>: Set the cmap1 palette using the specified cmap1*.pal format file</dt> 
 
<dt><b>plspause</b>: Set the pause (on end-of-page) status</dt> 
 
<dt><b>plsstrm</b>: Set current output stream</dt> 
 
<dt><b>plssub</b>: Set the number of subpages in x and y</dt> 
 
<dt><b>plssym</b>: Set symbol size</dt> 
 
<dt><b>plstar</b>: Initialization</dt> 
 
<dt><b>plstart</b>: Initialization</dt> 
 
<dt><b>plstransform</b>: Set a global coordinate transform function</dt> 
 
<dt><b>plstring</b>: Plot a glyph at the specified points</dt> 
 
<dt><b>plstring3</b>: Plot a glyph at the specified 3D points</dt> 
 
<dt><b>plstripa</b>: Add a point to a strip chart</dt> 
 
<dt><b>plstripc</b>: Create a 4-pen strip chart</dt> 
 
<dt><b>plstripd</b>: Deletes and releases memory used by a strip chart</dt> 
 
<dt><b>plstyl</b>: Set line style</dt> 
 
<dt><b>plsurf3d</b>: Plot shaded 3-d surface plot</dt> 
 
<dt><b>plsurf3dl</b>: Plot shaded 3-d surface plot for z[x][y] with y index limits</dt> 
 
<dt><b>plsvect</b>: Set arrow style for vector plots</dt> 
 
<dt><b>plsvpa</b>: Specify viewport in absolute coordinates</dt> 
 
<dt><b>plsxax</b>: Set x axis parameters</dt> 
 
<dt><b>plsyax</b>: Set y axis parameters</dt> 
 
<dt><b>plsym</b>: Plot a glyph at the specified points</dt> 
 
<dt><b>plszax</b>: Set z axis parameters</dt> 
 
<dt><b>pltext</b>: Switch to text screen</dt> 
 
<dt><b>pltimefmt</b>: Set format for date / time labels</dt> 
 
<dt><b>plvasp</b>: Specify viewport using aspect ratio only</dt> 
 
<dt><b>plvect</b>: Vector plot</dt> 
 
<dt><b>plvpas</b>: Specify viewport using coordinates and aspect ratio</dt> 
 
<dt><b>plvpor</b>: Specify viewport using normalized subpage coordinates</dt> 
 
<dt><b>plvsta</b>: Select standard viewport</dt> 
 
<dt><b>plw3d</b>: Configure the transformations required for projecting a 3D surface on a 2D window</dt> 
 
<dt><b>plwidth</b>: Set pen width</dt> 
 
<dt><b>plwind</b>: Specify window</dt> 
 
<dt><b>plxormod</b>: Enter or leave xor mode</dt> 

</dl> <h2>AUTHORS</h2>
<p>Many developers (who are credited at http://plplot.sourceforge.net/credits.php) have contributed to PLplot over its long history.</p> <h2>SEE ALSO</h2>
<p>PLplot documentation at http://plplot.sourceforge.net/documentation.php.</p>

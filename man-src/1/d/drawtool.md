---
title: "drawtool(1)"
name: "drawtool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-drawtool/"
description: "drawtool – idraw with extensions"
---

<p>drawtool – idraw with extensions</p> <h2>SYNOPSIS</h2>
<pre><code>drawtool -import n ['X-params'] [file]</code></pre><h2>DESCRIPTION</h2>
<p>drawtool is an extended version of idraw (originally from the InterViews 3.1). Based on the ivtools OverlayUnidraw library, it adds the following features:</p>
<dl> 
 
<dd>- double-buffered graphics drawing <p>- 3d Motif-like menus and buttons</p> <p>- readable text save/restore</p> <p>- polygon intersection and clipping tools</p> <p>- graphical object attribute annotations</p> </dd>
</dl>
<p>drawtool is derived from idraw, and implements the same set of pulldown commands and palette of toolbuttons. Read the idraw man page for details on that part of the drawtool user interface. This page lists only the extensions to idraw embodied in drawtool.</p>
<p>drawtool saves and restores documents in a readable text format. This allows for manual or programmatic creation of drawtool files. idraw-format documents can still be imported with the &quot;Import Graphic&quot; command, and exported with the Print command (both under the File menu).</p>
<p>In addition to idraw format, the &quot;Import Graphic&quot; command supports the importing of encapsulated drawtool files, and the following image file formats: TIFF, X11 Bitmap, PBM, PGM, and PPM. Compression via compress (.Z) and gzip (.gz) is recognized and handled for the script files themselves and the PBM, PGM, and PPM image formats.</p>
<p>There is also support for opening (via command line or dialog box) and importing via the net (to the -import port) any arbitrary PostScript file using the pstoedit filter, and any GIF, TIFF, or JPEG image, using respectively the giftopnm, tifftopnm, or djpeg filters.</p>
<p>The &quot;Export Clipboard&quot; command writes the contents of the clipboard out in idraw or drawtool format.</p>
<p>Commands have been added to the Edit menu for selecting by attributes (on the graphic objects) and clipping one polygon against another.</p>
<p>The View menu has been expanded with zoom and pan commands, plus commands to hide/show graphics and fix graphic sizes and locations. In addition the viewer's panning and zooming can be chained to other viewers, and the pointer device can be put into a continuous &quot;scribble&quot; mode useful when drawing multilines or polygons.</p>
<p>The tools have been extended with a possible six new tools: Annotate, Attribute, ClipRect, ClipPoly, ConvexHull, and GraphicLoc. Annotate brings up a text editor in which graphic-specific text can be entered and/or edited. Attribute brings up a dialog box to create/edit property lists for the selected graphic. ClipRect and ClipPoly clip polygons, rectangles, lines, and multilines if drawtool has been built with the clippoly library (otherwise just lines and rectangles). ConvexHull is a convex hull drawing tool available if qhull can be found in your path. GraphicLoc displays the coordinates of a mouse-click relative to the graphic that has been clicked on. This is relative to the original screen coordinates of the graphic when created (or the origin of the raster if an image). Subsequent rotations and transformations can give this a non-obvious value.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>&quot;-import n&quot;</dt> 
<dd>specifies the port number to run the import service on. The import service accepts connections over the net and reads drawtool or idraw documents and pbmplus image formats (PBM/PGM/PPM), plus JPEG, GIF, TIFF, and the non-raster portions of arbitrary PostScript if appropriate filters are available (djpeg, giftopnm, tifftopnm, pstoedit). &quot;-color5&quot; selects a colormap with 5 values per color or 125 entries (5 cubed).  </dd>
</dl>
<p>&quot;-nocolor6&quot; overrides the selection of a colormap with 6 values per color or 216 entries (6 cubed).</p>

<p>&quot;-gray5&quot; selects a colormap with 5 bits of gray-level intensity (32 gray-levels) arranged to maximize rubberband visibility.</p>

<p>&quot;-gray6&quot; selects a colormap with 6 bits of gray-level intensity (64 gray-levels) arranged to maximize rubberband visibility.</p>

<p>&quot;-gray7&quot; selects a colormap with 7 bits of gray-level intensity (128 gray-levels) arranged to maximize rubberband visibility.</p>

<p>&quot;-dithermap&quot; causes imported JPEG rasters to be mapped to the standard colormap (the default without -nocolor6) and dithered to avoid color banding.</p>

<p>&quot;-opaque_off&quot; (or &quot;-opoff&quot;) disables the opaque (visible) interactive transformations of graphics.</p>

<p>&quot;-pagecols&quot; (or &quot;-ncols&quot;) sets the horizontal page extent in pixels.</p>

<p>&quot;-pagerows&quot; (or &quot;-nrows&quot;) sets the vertical page extent in pixels.</p>

<p>&quot;-panner_align tl|tc|tr|cl|c|cr|cl|bl|br|l|r|t|b|hc|vc&quot; (or &quot;-pal ...&quot;) selects the alignment of the panner display.</p>

<p>&quot;-panner_off&quot; (or &quot;-poff&quot;) disables the panner display.</p>

<p>&quot;-slider_off&quot; (or &quot;-soff&quot;) disables the slider display.</p>

<p>&quot;-zoomer_off&quot; (or &quot;-zoff&quot;) disables the zoomer display.</p>

<p>&quot;-ptrloc&quot; enables display of the current pointer location.</p>

<p>&quot;-scribble_pointer (or &quot;-scrpt&quot;) enables continuous line drawing.</p>

<p>&quot;-toolbarloc r|l&quot; (or &quot;-tbl ...&quot;) selects the toolbar location.</p>

<p>Also see &quot;-help&quot; and the idraw man page for more options.</p>
 <h2>SEE ALSO</h2>
<p>	idraw(1)</p>
 <h2>WEB PAGE</h2>
<p>	 http://www.ivtools.org/ivtools/drawtool.html</p>

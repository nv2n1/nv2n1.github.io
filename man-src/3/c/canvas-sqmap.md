---
title: "canvas::sqmap(3)"
name: "canvas-sqmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-sqmap/"
description: "canvas::sqmap – Canvas with map background based on square tiles"
---

<p>canvas::sqmap – Canvas with map background based on square tiles</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require Tk 8.4</p><p>package require snit</p><p>package require uevent::onidle</p><p>package require cache::async</p><p>package require canvas::sqmap ?0.3.1?</p><p>::canvas::sqmap pathName ?options?</p><p>canvasName image set cell image</p><p>canvasName image unset cell</p><p>canvasName flush</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides an extended canvas widget for the display of maps based on a set of square image tiles. The tiles are the background of the canvas, with all other canvas items added always shown in front of them. The number of tiles shown, tile size, and where to get the images to show are all configurable.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::sqmap</b> <i>pathName</i> ?options?</dt> 
<dd>Creates the canvas <i>pathName</i> and configures it. The new widget supports all of the options and methods of a regular canvas, plus the options and methods described below. <p>The result of the command is <i>pathName</i>.</p> </dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>-grid-cell-width</b></dt> 
<dd>The value for this option is a non-negative integer. It specifies the width of the cells the background is made up of.</dd> 
<dt><b>-grid-cell-height</b></dt> 
<dd>The value for this option is a non-negative integer. It specifies the height of the cells the background is made up of.</dd> 
<dt><b>-grid-cell-command</b></dt> 
<dd>The value for this option is a command prefix. It is invoked whenever the canvas needs the image for a specific cell of the background, with two additional arguments, the id of the cell, and a command prefix to invoke when the image is ready, or known to not exist. <p>The id of the cell is a 2-element list containing the row and column number of the cell, in this order. The result command prefix (named &quot;$result&quot; in the example below) has to be invoked with either two or three arguments, i.e.</p> </dd>
</dl> <pre>    $result set   $cellid $image ; # image is known and ready
    $result unset $cellid        ; # image does not exist
</pre> <dl> 
 
<dd>This option may be left undefined, i.e. the canvas can operate without it. In that case the only images shown in grid cells are those explicitly set with the method <b>image set</b>, see the next section. All other grid cells will simply be empty.</dd>
</dl>
<dl> 
<dt><b>-viewport-command</b></dt> 
<dd>This option specifies a command prefix to invoke when the viewport of the canvas is changed, to allow users keep track of where in the scroll-region we are at all times. This can be used, for example, to drive derivate displays, or to keep items in view by moving them as the viewport moves.</dd> 
<dt><b>-image-on-load</b></dt> 
<dd>The value for this option is an image. If specified the image is shown in a cell while the actual image for that cell is getting loaded through the callback specified by the <b>-grid-cell-command</b>.</dd> 
<dt><b>-image-on-unset</b></dt> 
<dd>The value for this option is an image. If specified the image is shown in a cell for which the callback specified by the <b>-grid-cell-command</b> reported that there is no actual image to be shown.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt><i>canvasName</i> <b>image set</b> <i>cell</i> <i>image</i></dt> 
<dd>Invoking this method places the <i>image</i> into the specified <i>cell</i> of the background. The cell is given as a 2-element list containing row and column number, in this order. <p>Note that an image is allowed to be associated with and displayed in multiple cells of the canvas.</p> </dd> 
<dt><i>canvasName</i> <b>image unset</b> <i>cell</i></dt> 
<dd>Invoking this method declares the specified <i>cell</i> of the background as empty, an existing image shown by this cell will be forgotten. The cell is given as a 2-element list containing row and column number, in this order.</dd> 
<dt><i>canvasName</i> <b>flush</b></dt> 
<dd>Invoking this method forces the canvas to completely reload the images for all cells. Do not use this method if the canvas is operated without a <b>-grid-cell-command</b>, as in that case the canvas will simply forget all images without being able to reload them.</dd>
</dl> <h2>IMAGE OWNERSHIP</h2>
<p>Note that the canvas <i>does not</i> take ownership of the images it shows in the background. In other words, when we say that the canvas forgets an image this means only that the association between a grid cell and shown image is broken. The image is <i>not</i> deleted. Managing the lifecycle of the images shown by the canvas is responsibility of the user of the canvas.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, cell, grid, image, map, square map, tile</p>

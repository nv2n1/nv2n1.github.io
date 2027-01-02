---
title: "ivview(1)"
name: "ivview"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ivview/"
description: "ivview – fast, interactive 3D viewer of Inventor files"
---

<p>ivview – fast, interactive 3D viewer of Inventor files</p> <h2>SYNOPSIS</h2>
<pre><code>ivview [-hpw]
[files | &lt; file]</code></pre><h2>DESCRIPTION</h2>
<p><i>ivview</i> reads an Inventor file (or files) and provides a simple interface to quickly view 3D data. The input files must be valid Inventor 3D files (versions 1.0 or 2.0). All the files specified at the command line are read in and rendered.</p>
<p>ivview presents a single window containing an Inventor viewer (<i>examiner viewer</i> or the <i>walk viewer</i>) and a menu bar.</p>
<p>Note that if you click and hold the right mouse button, the viewer pop-up capabilities will be displayed. Also, note that the viewer has a help card that provides detailed instruction on how to use it.</p>
<p>The menu bar contains the following menus:</p>
<dl> 
<dt><i>File</i></dt> 
<dd>This menu presents a file <i>Open</i> button, (reads an Inventor file and replaces existing object), an <i>About</i> button, (displays information about the program), and a <i>Quit</i> button.</dd> 
<dt><i>Options</i></dt> 
<dd>This menu includes a <i>High quality transparency</i> toggle button that turns the high-quality transparency option on and off (high quality uses DELAYED_BLEND transparency, low quality uses SCREEN_DOOR transparency), and an <i>Edit background color</i> button that pops up the Inventor Color Editor to change the background color.</dd> 
<dt><i>Optimize</i></dt> 
<dd>This menu includes an <i>Optimize for speed</i> toggle button that will run the <b>ivfix</b> utility and a <i>Cull backfaces</i> toggle button that will insert an <b>SoShapeHints</b> node that will cause only front-facing polygons to be drawn. When checked, both of these options apply to the current scene and any scenes read in using the File/Open menu. Note that the <b>ivfix</b> utility completely restructures the scene, losing any interaction or animation nodes or engines.</dd>
</dl> <h2>OPTIONS</h2>
<p>The following command line options are allowed:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Prints the usage message for ivview.</dd> 
<dt><b>-p</b></dt> 
<dd>Enables the performance meter. Off by default.</dd> 
<dt><b>-w</b></dt> 
<dd>Use an <b>SoXtWalkViewer</b> instead of the default <b>SoXtExaminerViewer.</b> Off by default. This option is incompatible with the -p option.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd><b>ivview &lt; /usr/share/data/models/toys/jackInTheBox.iv</b></dd> 
 
<dd><b>ivview -w /usr/share/data/models/buildings/Barcelona.iv</b></dd> 
 
<dd><b>ivview myCameraAndLights.iv myObject.iv</b>  </dd>
</dl> <h2>SOURCE CODE</h2>
<p>Note that the source code to <i>ivview</i> comes with the <i>Open Inventor 3D Toolkit.</i></p> <h2>FILES</h2>
<p>/usr/share/data/models/* - Sample Inventor data files /usr/share/src/Inventor/tools/ivview/* - Source to ivview</p> <h2>SEE ALSO</h2>
<p>inventor, ivfix, ivcat, ivinfo, SceneViewer, gview</p>

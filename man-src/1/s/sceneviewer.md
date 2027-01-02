---
title: "SceneViewer(1)"
name: "sceneviewer"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sceneviewer/"
description: "SceneViewer – 3d editor and viewer for Inventor scenes"
---

<p>SceneViewer – 3d editor and viewer for Inventor scenes</p> <h2>SYNOPSIS</h2>
<pre><code>SceneViewer [-e env_file] [file]</code></pre><h2>DESCRIPTION</h2>
<p><i>SceneViewer</i> is a program for viewing and interacting with Inventor scene graph files (the SGI 3D file format standard). <i>SceneViewer</i> was written to demonstrate Inventor features, and serves as the basis for the IRIS Explorer Render Module.</p>
<p>When SceneViewer is run, a window appears containing the Inventor <i>examiner viewer</i> and a menu bar. The viewer allows the user to interactively change the view of the scene through direct manipulation, or indirect slider and push button controls. The menu bar contains the following menus:</p>
<dl> 
<dt><i>File</i></dt> 
<dd>This menu supports file reading and writing, and launches a dialog for printing to a printer or to PostScript file.</dd> 
<dt><i>Edit</i></dt> 
<dd>This menu enables copy and paste of 3D data, selecting all objects, and deleting the currently selected objects.</dd> 
<dt><i>Viewing</i></dt> 
<dd>This menu controls viewing options. It allows different viewing paradigms to be employed: the <i>examiner</i> viewer which provides a virtual trackball interface, the <i>fly-through</i> viewer for traveling through expansive data sets, the <i>walk</i> viewer for architectural walk-throughs, and the <i>plane</i> viewer for orthographic projections. The menu also enables different types of transparency, fog effects, antialiasing, and background color controls.</dd> 
<dt><i>Selection</i></dt> 
<dd>This menu allows the different selection policies to be demonstrated. A selection policy determines how objects get added and removed from the collection of selected objects.</dd> 
<dt><i>Editors</i></dt> 
<dd>This menu launches the material editor and transform sliders. An object must be selected for the menu to be active.</dd> 
<dt><i>Manips</i></dt> 
<dd>This menu allows different manipulators to act on the current selection, including the <i>trackball, handle box, jack, center ball,</i> and <i>transform box.</i> Manipulators can also be turned off, in which case selected objects are surrounded with a red wireframe box highlight.</dd> 
<dt><i>Lights</i></dt> 
<dd>This menu allows directional, point, and spot lights to be created and edited. It also allows lights to be turned on and off.</dd>
</dl>
<p>For more information on how to use the viewers and editors employed by the scene viewer, please see SceneViewer's runtime help cards.</p> <h2>SOURCE CODE</h2>
<p>Note that the source code to <i>SceneViewer</i> comes with the <i>Open Inventor 3d Toolkit.</i></p> <h2>OPTIONS</h2>
<p>The following command line options are allowed:</p>
<dl> 
<dt><b>-e</b><i> env_file</i></dt> 
<dd>Read the passed environment file, and use the lights, camera, and environment settings found there.</dd>
</dl> <h2>FILES</h2>
<p>/usr/share/data/models/* - Sample 3D data files /usr/share/src/Inventor/demos/SceneViewer/* - Source to SceneViewer</p> <h2>SEE ALSO</h2>
<p>drop, gview, inventor, ivcat, ivview, maze, noodle, qmorf, revo, showcase, textomatic</p>

---
title: "canvas::track::lines(3)"
name: "canvas-track-lines"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-track-lines/"
description: "canvas::track::lines – Manage a group of rubber band lines"
---

<p>canvas::track::lines – Manage a group of rubber band lines</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::tag ?0.1?</p><p>::canvas::track lines objectName canvas</p><p>objectName destroy</p><p>objectName start current p...</p><p>objectName move current</p><p>objectName done</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a utility class managing the drawing of set of semi-crosshair (rubberband) lines.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>::canvas::track</b> <b>lines</b> <i>objectName</i> <i>canvas</i></dt> 
<dd>This, the class command, creates and configures a new instance of the tracker, named <i>objectName</i>. The instance will be connected to the specified <i>canvas</i> widget. <p>The result of the command is the fully qualified name of the instance command.</p> </dd>
</dl> <h2>INSTANCE API</h2>
<p>Instances of this class provide the following API:</p>
<dl> 
<dt><b>objectName</b> <b>destroy</b></dt> 
<dd>This method destroys the instance and releases all its internal resources. <p>This operation does destroy the items representing the tracked lines. It does not destroy the attached canvas.</p> <p>The result of the method is an empty string.</p> </dd> 
<dt><b>objectName</b> <b>start</b> <i>current</i> <i>p</i>...</dt> 
<dd>This method starts the tracking of a set of lines, one line per point <i>p</i>, which specifies the destination end-point of each line. All lines will have <i>current</i> as a common end-point. <p>Note that a previously tracked set of lines is removed.</p> <p>The result of the method is an empty string.</p> <p>Each point is specified through a 2-element list containing its x- and y-coordinates, in this order.</p> </dd> 
<dt><b>objectName</b> <b>move</b> <i>current</i></dt> 
<dd>This method updates the shared end-point of all rubberbands and redraws them. <p>The result of the method is an empty string.</p> <p>The point is specified through a 2-element list containing its x- and y-coordinates, in this order.</p> </dd> 
<dt><b>objectName</b> <b>done</b></dt> 
<dd>This method ends the tracking of the current set of lines and removes them from the canvas.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, crosshair, rubberband, tracking</p>

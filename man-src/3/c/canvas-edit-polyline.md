---
title: "canvas::edit::polyline(3)"
name: "canvas-edit-polyline"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-edit-polyline/"
description: "canvas::edit::polyline – Editing a polyline on a canvas"
---

<p>canvas::edit::polyline – Editing a polyline on a canvas</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::edit::points ?0.1?</p><p>package require canvas::edit::polyline ?0.2?</p><p>::canvas::edit polyline objectName canvas options...</p><p>objectName destroy</p><p>objectName enable</p><p>objectName disable</p><p>objectName active</p><p>objectName add x y</p><p>objectName clear</p><p>activeCmd editorObj id</p><p>createCmd canvas x y</p><p>dataCmd editorObj coordinates</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class whose instances handle editing a single poly-line (or -gon) on a canvas. Instances can be configured with regard to the visual appearance of the markers denoting the line's vertices, as well as if the line is to be closed or not, and further if a closed line has to be convex or not. Note that instances do not store the edited polyline themselves, but delegate this to a configurable object.</p> <h2>INTERACTION</h2>
<p>The polyline editor internally uses an instance of package <b>canvas::edit::points</b>, and inherits all the options and behaviours for it. The color options are additionally applied to the line element of this editor</p>
<p>Beyond that it provides 2 options to configure the editing mode, and one option to customize the line/polygon item used to render the line through the points.</p>
<p>The main editing mode is controlled by option <b>-closed</b> for <i>line</i> (i.e. open) versus <i>polygon</i> (i.e. closed). The default is line/open mode.</p>
<p>In polygon/closed mode the option <b>-convex</b> controls if the editor enforces convexity of the polygon, or not. The default is no enforcement of convexity.</p>
<p>The option <b>-line-config</b> enables basic customization of the line/polygon item. Note that it cannot overide the inherited color options.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>::canvas::edit</b> <b>polyline</b> <i>objectName</i> <i>canvas</i> <i>options</i>...</dt> 
<dd>This, the class command, creates and configures a new instance of a polyline editor, named <i>objectName</i>. The instance will be connected to the specified <i>canvas</i> widget. <p>The result of the command is the fully qualified name of the instance command.</p> <p>The options accepted here, and their values, are explained in the section <b>Options</b>.</p> </dd>
</dl> <h2>INSTANCE API</h2>
<p>Instances of the polyline editors provide the following API:</p>
<dl> 
<dt><b>objectName</b> <b>destroy</b></dt> 
<dd>This method destroys the polyline editor and releases all its internal resources. <p>Note that this operation does not destroy the items the editor managed on the attached canvas, nor the canvas itself.</p> <p>The result of the method is an empty string.</p> </dd> 
<dt><b>objectName</b> <b>enable</b></dt> 
<dd>This method activates editing of the polyline on the canvas. This is the default after instance creation. A call is ignored if the editor is already active. <p>The result of the method is an empty string.</p> <p>The complementary method is <b>disable</b>. The interogatory method for the current state is <b>active</b>.</p> </dd> 
<dt><b>objectName</b> <b>disable</b></dt> 
<dd>This method disables editing of the polyline on the canvas. A call is ignored if the editor is already disabled. <p>The result of the method is an empty string.</p> <p>The complementary method is <b>enable</b>. The interogatory method for the current state is <b>active</b>.</p> </dd> 
<dt><b>objectName</b> <b>active</b></dt> 
<dd>This method queries the editor state. <p>The result of the method is a boolean value, <b>true</b> if the editor is active, and <b>false</b> otherwise, i.e. disabled.</p> <p>The methods to change the state are <b>enable</b> and <b>disable</b>.</p> </dd> 
<dt><b>objectName</b> <b>add</b> <i>x</i> <i>y</i></dt> 
<dd>This method programmatically adds a vertex at the specified location to the line. <p>The result of the method is an empty string.</p> <p>Note that this method goes through the whole set of callbacks invoked when the user interactively creates a vertex, i.e. <b>-create-cmd</b>, and, more importantly, <b>-data-cmd</b>.</p> <p>One important difference however. The new vertex is always added at the end of the line, whereas interactive creation uses heuristics to splice it into the line at a suitable location.</p> <p>This is the method through which to load the vertices of a pre-existing line into an editor instance.</p> </dd> 
<dt><b>objectName</b> <b>clear</b></dt> 
<dd>This method programmatically removes all vertices from the editor, essentially removing the whole line. <p>The result of the method is an empty string.</p> <p>Note that this method goes through the same callbacks invoked when the user interactively removes a vertex, i.e. <b>-data-cmd</b>.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>The class command accepts the following options</p>
<dl> 
<dt><b>-active-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when the mouse enters or leaves the line or a point managed by the instance. <p>If not specified it defaults to an empty command which does nothing.</p> <p>The signature of this command prefix is</p> </dd>
</dl> <dl> 
<dt><b>activeCmd</b> <i>editorObj</i> <i>id</i></dt> 
<dd> <p>The <i>id</i> identifies the entered object.</p> <p>An empty <i>id</i> indicates that the last entered object was left.</p> <p>The value <b>line</b> indicates that the line was entered.</p> <p>A numeric value <b>N</b> indicates that the <b>N</b>'th vertex of the line was entered, counting from <b>0</b>.</p> <p>The result of this method is ignored.</p> </dd>
</dl> <dl> 
<dt><b>-add-remove-point</b> <i>eventspec</i></dt> 
<dd>The value of this option is an event specification (without bracketing angles) declaring which event will trigger adding and removing a point. <p>This option can only be set at construction time.</p> <p>The default setup uses different events for adding and removing points, <b>ButtonPress-1</b> and <b>ButtonPress-2</b> respectively.</p> <p>When using this option the same event is used for both operations. This is no problem because adding is bound as canvas-global event while removal is bound to the relevant canvas items.</p> </dd> 
<dt><b>-closed</b> <i>boolean</i></dt> 
<dd>The value of this option is a boolean flag indicating if the edited polyline is closed, i.e. a loop, or not. <i>NOTE</i> that a proper loop requires at least 3 points. For less than that an open line is shown, or even just a point. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to <b>false</b></p> </dd> 
<dt><b>-color</b> <i>colorspec</i></dt> 
<dd>The value of this option is the fill color for the default item created when adding a point, and no <b>-create-cmd</b> is specified. <p>The default value is <b>SkyBlue2</b>.</p> </dd> 
<dt><b>-convex</b> <i>boolean</i></dt> 
<dd>The value of this option is a boolean flag indicating if the edited polyline is strictly convex, or not. This option has meaning if and only if option <b>-closed</b> is configured to be <b>true</b>. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to <b>false</b></p> </dd> 
<dt><b>-create-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when it has to create a new vertex. <p>While this option can be set after construction, it is recommended to use this feature only as a means of inserting custom processing to be done at creation time which remembers and calls the previous value of the option.</p> <p>If not specified it defaults to a command which will create a black-bordered blue circle of radius 3 centered on the location of the new point.</p> <p>The signature of this command prefix is</p> </dd>
</dl> <dl> 
<dt><b>createCmd</b> <i>canvas</i> <i>x</i> <i>y</i></dt> 
<dd>The result of the command prefix <i>must</i> be a list of the canvas items it created to represent the marker. Note here that the visual representation of a &quot;vertex&quot; may consist of multiple canvas items in an arbitrary shape. <p>The returned list of items is allowed to be empty, and such is taken as signal that the callback vetoed the creation of the vertex.</p> </dd>
</dl> <dl> 
<dt><b>-data-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when the line was edited in some way (vertex added, removed, moved). This is how the editor delegates the actual storage of the line information to an outside object. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to an empty string and is ignored by the editor, i.e. not invoked.</p> <p>The signature of this command prefix is</p> </dd>
</dl> <dl> 
<dt><b>dataCmd</b> <i>editorObj</i> <i>coordinates</i></dt> 
<dd>This callback is invoked when the line was changed either interactively, or programmatically. See instance method <b>add</b> for the latter. <p>The <i>editorObj</i> identifies the instance invoking the callback, whereas <i>coordinates</i> is a list of vertex locations, with each location a pair of x- and y-coordinates.</p> <p>The result of this method is ignored.</p> </dd>
</dl> <dl> 
<dt><b>-drag-point</b> <i>eventspec</i></dt> 
<dd>The value of this option is an event specification (without bracketing angles) declaring which event will trigger a drag action on points. <p>This option can only be set at construction time.</p> <p>The default specification is <b>ButtonPress-3</b>.</p> </dd> 
<dt><b>-hilit-color</b> <i>colorspec</i></dt> 
<dd>The value of this option is the highlight color for the default item created when adding a point, and no <b>-highlight-cmd</b> is specified. <p>The default value is <b>red</b>.</p> </dd> 
<dt><b>-kind</b> <i>name</i></dt> 
<dd>The value of this option is the canvas item type for the default item created when adding a point, and no <b>-create-cmd</b> is specified. Only item types specified through a bounding box are suitable. <p>The default value is <b>oval</b>.</p> </dd> 
<dt><b>-line-config</b> <i>list</i></dt> 
<dd>The value of this option is a list of options and their values to be applied to the internal line/polygon item whenever it is regenerated after changes. Note that these options <i>cannot</i> override the principal coloring of the line/polygon as applied by the main options <b>-color</b> and <b>-hilit-color</b>. <p>If not specified it defaults to the empty list.</p> </dd> 
<dt><b>-radius</b> <i>int</i></dt> 
<dd>The value of this option is the radius for the default item created when adding a point, and no <b>-create-cmd</b> is specified. <p>The default value is <b>3</b>.</p> </dd> 
<dt><b>-tag</b> <i>string</i></dt> 
<dd>The value of this option is the name of the canvas tag with which to identify all items of all vertices managed by the editor. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to <b>POLYLINE</b></p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, editing, polyline</p>

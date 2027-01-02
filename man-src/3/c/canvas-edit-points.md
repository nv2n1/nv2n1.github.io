---
title: "canvas::edit::points(3)"
name: "canvas-edit-points"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-edit-points/"
description: "canvas::edit::points – Editing a cloud of points on a canvas"
---

<p>canvas::edit::points – Editing a cloud of points on a canvas</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::edit::points ?0.3?</p><p>::canvas::edit points objectName canvas options...</p><p>objectName destroy</p><p>objectName enable</p><p>objectName disable</p><p>objectName active</p><p>objectName add x y</p><p>objectName clear</p><p>activeCmd editorObj id</p><p>createCmd canvas x y</p><p>dataCmd add editorObj id x y</p><p>dataCmd remove editorObj id</p><p>dataCmd move start editorObj id</p><p>dataCmd move delta editorObj id x y dx dy</p><p>dataCmd move done editorObj id</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class whose instances handle editing a cloud of point markers on a canvas. Instances can be configured with regard to the visual appearance of markers. Note that instances do not store the edited points themselves, but delegate this to a configurable object.</p> <h2>INTERACTION</h2>
<p>The default bindings enable the creation, removal and dragging of point (markers) using the mouse buttons 1, 2, and 3. Specifically:</p>
<dl> 
<dt>[1]</dt> 
<dd>Clicking anywhere with button 1 adds a new point.</dd> 
<dt>[2]</dt> 
<dd>Clicking on a point with button 2 removes that point.</dd> 
<dt>[3]</dt> 
<dd>Clicking on a point with button 3 starts a drag operation ending with the release of the button.</dd>
</dl>
<p>The option <b>-drag-point</b> can be used to change the button used to initiate drag operations. Note that the option value may not only contain the button number, but also modifier prefix separated from the button by a dash &quot;<b>-</b>&quot;. The recognized modifiers are <b>Control</b>, <b>Shift</b>, and <b>Alt</b>.</p>
<p>The option <b>-add-remove-point</b> can be used to change the button used to add/remove points. This works because removal is an item binding, while adding is canvas global. The option recognizes the same syntax for button as <b>-drag-point</b>.</p>
<p>In the standard configuration the canvas item representing a point is a circle configured using the appearance options <b>-color</b>, <b>-hilit-color</b>, and <b>-radius</b>. Their defaults are <b>Skyblue2</b>, <b>red</b>, and <b>3</b>, repsectively.</p>
<p>The option <b>-kind</b> can be used to slightly customize the canvas item to any kind accepting the item options <b>-width</b>, <b>-outline</b>, <b>-fill</b>, and <b>-activefill</b>.</p>
<p>For more extensive customization its is necessary to configure a creation callback using option <b>-create-cmd</b>. The callback takes the canvas and x. y coordinates as arguments, in this order, and is expected to return a list of the canvas items representing the point.</p>
<p>Note the plural. With the callback it is possible to visualize a point using a group of items.</p>
<p>Further note that when the callback return an empty list no point is created. In other words, the callback can also be used to perform checks if a point at the given location is desirable, or not. This can be combined with the default creation behaviour as the option can be queried, and its default value is the callback for the default behaviour.</p>
<p>Keeping with the callback for a bit, the option <b>-active-cmd</b> sets a callback invoked whenever the mouse is over one of the created points, i.e. active. This can be used to drive derived displays. For example highlighting the point's entry in a table or other widget.</p>
<p>The last option of importance is <b>-tag</b>. Its value is the name of the canvas tag used to mark all the items owned, i.e. created and managed by an. The default is <b>POINT</b>.</p>
<p>When attaching multiple instances of this behaviour to the same canvas each instance has to be configured with a unique tag, to prevent them from interfering with each other.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>::canvas::edit</b> <b>points</b> <i>objectName</i> <i>canvas</i> <i>options</i>...</dt> 
<dd>This, the class command, creates and configures a new instance of a point cloud editor, named <i>objectName</i>. The instance will be connected to the specified <i>canvas</i> widget. <p>The result of the command is the fully qualified name of the instance command.</p> <p>The options accepted here, and their values, are explained in the section <b>Options</b>.</p> </dd>
</dl> <h2>INSTANCE API</h2>
<p>Instances of the point cloud editors provide the following API:</p>
<dl> 
<dt><b>objectName</b> <b>destroy</b></dt> 
<dd>This method destroys the point cloud editor and releases all its internal resources. <p>Note that this operation does not destroy the items of the point markers the editor managed on the attached canvas, nor the canvas itself.</p> <p>The result of the method is an empty string.</p> </dd> 
<dt><b>objectName</b> <b>enable</b></dt> 
<dd>This method activates editing of the point cloud on the canvas. This is the default after instance creation. A call is ignored if the editor is already active. <p>The result of the method is an empty string.</p> <p>The complementary method is <b>disable</b>. The interogatory method for the current state is <b>active</b>.</p> </dd> 
<dt><b>objectName</b> <b>disable</b></dt> 
<dd>This method disables editing of the point cloud on the canvas. A call is ignored if the editor is already disabled. <p>The result of the method is an empty string.</p> <p>The complementary method is <b>enable</b>. The interogatory method for the current state is <b>active</b>.</p> </dd> 
<dt><b>objectName</b> <b>active</b></dt> 
<dd>This method queries the editor state. <p>The result of the method is a boolean value, <b>true</b> if the editor is active, and <b>false</b> otherwise, i.e. disabled.</p> <p>The methods to change the state are <b>enable</b> and <b>disable</b>.</p> </dd> 
<dt><b>objectName</b> <b>add</b> <i>x</i> <i>y</i></dt> 
<dd>This method programmatically creates a point at the specified location. <p>The result of the method is an empty string.</p> <p>Note that this method goes through the whole set of callbacks invoked when the user interactively creates a point, i.e. <b>-create-cmd</b>, and, more importantly, <b>-data-cmd</b>.</p> <p>This is the method through which to load pre-existing points into an editor instance.</p> </dd> 
<dt><b>objectName</b> <b>clear</b></dt> 
<dd>This method programmatically removes all points from the editor. <p>The result of the method is an empty string.</p> <p>Note that this method goes through the same callback invoked when the user interactively removes a point, i.e. <b>-data-cmd</b>.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>The class command accepts the following options</p>
<dl> 
<dt><b>-active-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when the mouse enters or leaves a point managed by the instance. <p>If not specified it defaults to an empty command which does nothing.</p> <p>The signature of this command prefix is</p> </dd>
</dl> <dl> 
<dt><b>activeCmd</b> <i>editorObj</i> <i>id</i></dt> 
<dd> <p>The <i>id</i> identifies the point within the editor.</p> <p>An empty <i>id</i> indicates that the last entered point was left.</p> <p>The result of this method is ignored.</p> </dd>
</dl> <dl> 
<dt><b>-add-remove-point</b> <i>eventspec</i></dt> 
<dd>The value of this option is an event specification (without bracketing angles) declaring which event will trigger adding and removing a point. <p>This option can only be set at construction time.</p> <p>The default setup uses different events for adding and removing points, <b>ButtonPress-1</b> and <b>ButtonPress-2</b> respectively.</p> <p>When using this option the same event is used for both operations. This is no problem because adding is bound as canvas-global event while removal is bound to the relevant canvas items.</p> </dd> 
<dt><b>-color</b> <i>colorspec</i></dt> 
<dd>The value of this option is the fill color for the default item created when adding a point, and no <b>-create-cmd</b> is specified. <p>The default value is <b>SkyBlue2</b>.</p> </dd> 
<dt><b>-create-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when it has to create a new point. <p>While this option can be set after construction, it is recommended to use this feature only as a means of inserting custom processing to be done at creation time which remembers and calls the previous value of the option.</p> <p>If not specified it defaults to a command which will create a black-bordered blue circle of radius 3 centered on the location of the new point.</p> <p>The signature of this command prefix is</p> </dd>
</dl> <dl> 
<dt><b>createCmd</b> <i>canvas</i> <i>x</i> <i>y</i></dt> 
<dd>The result of the command prefix <i>must</i> be a list of the canvas items it created to represent the marker. Note here that the visual representation of a &quot;point&quot; may consist of multiple canvas items in an arbitrary shape. <p>The returned list of items is allowed to be empty, and such is taken as signal that the callback vetoed the creation of the point.</p> </dd>
</dl> <dl> 
<dt><b>-data-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when a point was edited in some way. This is how the editor delegates the actual storage of point information to an outside object. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to an empty string and is ignored by the editor, i.e. not invoked.</p> <p>The signatures of this command prefix are</p> </dd>
</dl> <dl> 
<dt><b>dataCmd</b> <b>add</b> <i>editorObj</i> <i>id</i> <i>x</i> <i>y</i></dt> 
<dd>This callback is invoked when a new point was added to the instance, either interactively, or programmatically. See instance method <b>add</b> for the latter. <p>The <i>id</i> identifies the point within the editor and will be used by the two other callbacks to specify which point to modify.</p> <p>The last two arguments <i>x</i> and <i>y</i> specify the location of the new point in canvas coordinates.</p> <p>The result of this method is ignored.</p> </dd> 
<dt><b>dataCmd</b> <b>remove</b> <i>editorObj</i> <i>id</i></dt> 
<dd>This callback is invoked when a point removed from the editor instance. <p>The <i>id</i> identifies the removed point within the editor.</p> <p>The result of this method is ignored.</p> </dd> 
<dt><b>dataCmd</b> <b>move start</b> <i>editorObj</i> <i>id</i></dt> 
<dd>This callback is invoked when the movement of a point in the editor instance has started. <p>The <i>id</i> identifies the point within the editor about to be moved.</p> <p>The result of this method is ignored.</p> </dd> 
<dt><b>dataCmd</b> <b>move delta</b> <i>editorObj</i> <i>id</i> <i>x</i> <i>y</i> <i>dx</i> <i>dy</i></dt> 
<dd>This callback is invoked when the point moved in the editor instance. <p>The <i>id</i> identifies the moved point within the editor, and the remaining arguments <i>x</i>, <i>y</i>, <i>dx</i>, and <i>dy</i> provide the new absolute location of the point, and full delta to the original location.</p> <p>At the time of the calls the system is <i>not</i> committed to the move yet. Only after method <b>move done</b> was invoked and has accepted or rejected the last position will the editor update its internal data structures, either committing to the new location, or rolling the move back to the original one.</p> <p>Given this the location data provided here should be saved only in temporary storage until then.</p> <p>The result of this method is ignored.</p> </dd> 
<dt><b>dataCmd</b> <b>move done</b> <i>editorObj</i> <i>id</i></dt> 
<dd>This callback is invoked when the movement of a point in the editor instance is complete. <p>The <i>id</i> identifies the moved point within the editor.</p> <p>The result of this method must be a boolean value. If the method returns <b>false</b> the move is vetoed and rollbed back.</p> </dd>
</dl> <dl> 
<dt><b>-drag-point</b> <i>eventspec</i></dt> 
<dd>The value of this option is an event specification (without bracketing angles) declaring which event will trigger a drag action on points. <p>This option can only be set at construction time.</p> <p>The default specification is <b>ButtonPress-3</b>.</p> </dd> 
<dt><b>-hilit-color</b> <i>colorspec</i></dt> 
<dd>The value of this option is the highlight color for the default item created when adding a point, and no <b>-highlight-cmd</b> is specified. <p>The default value is <b>red</b>.</p> </dd> 
<dt><b>-kind</b> <i>name</i></dt> 
<dd>The value of this option is the canvas item type for the default item created when adding a point, and no <b>-create-cmd</b> is specified. Only item types specified through a bounding box are suitable. <p>The default value is <b>oval</b>.</p> </dd> 
<dt><b>-radius</b> <i>int</i></dt> 
<dd>The value of this option is the radius for the default item created when adding a point, and no <b>-create-cmd</b> is specified. <p>The default value is <b>3</b>.</p> </dd> 
<dt><b>-tag</b> <i>string</i></dt> 
<dd>The value of this option is the name of the canvas tag with which to identify all items of all points managed by the editor. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to <b>POINT</b></p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, editing, point cloud, points</p>

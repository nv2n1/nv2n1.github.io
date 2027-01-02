---
title: "canvas::edit::quadrilateral(3)"
name: "canvas-edit-quadrilateral"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-edit-quadrilateral/"
description: "canvas::edit::quadrilateral – Editing a quadrilateral on a canvas"
---

<p>canvas::edit::quadrilateral – Editing a quadrilateral on a canvas</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::edit::points ?0.1?</p><p>package require canvas::edit::quadrilateral ?0.2?</p><p>::canvas::edit quadrilateral objectName canvas options...</p><p>objectName destroy</p><p>objectName enable</p><p>objectName disable</p><p>objectName active</p><p>objectName add x y</p><p>objectName clear</p><p>createCmd canvas x y</p><p>highlightCmd on canvas item</p><p>highlightCmd off canvas state</p><p>dataCmd editorObj coordinates</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a class whose instances handle the editing of a quadrilateral on a canvas. Instances can be configured with regard to the visual appearance (regular, and highlighted) of vertex markers. Note that instances do not store the edited quadrilateral themselves, but delegate this to a configurable object.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>::canvas::edit</b> <b>quadrilateral</b> <i>objectName</i> <i>canvas</i> <i>options</i>...</dt> 
<dd>This, the class command, creates and configures a new instance of a quadrilateral editor, named <i>objectName</i>. The instance will be connected to the specified <i>canvas</i> widget. <p>The result of the command is the fully qualified name of the instance command.</p> <p>The options accepted here, and their values, are explained in the section <b>Options</b>.</p> </dd>
</dl> <h2>INSTANCE API</h2>
<p>Instances of the quadrilateral editors provide the following API:</p>
<dl> 
<dt><b>objectName</b> <b>destroy</b></dt> 
<dd>This method destroys the quadrilateral editor and releases all its internal resources. <p>Note that this operation does not destroy the items the editor managed on the attached canvas, nor the canvas itself.</p> <p>The result of the method is an empty string.</p> </dd> 
<dt><b>objectName</b> <b>enable</b></dt> 
<dd>This method activates editing of the quadrilateral on the canvas. This is the default after instance creation. A call is ignored if the editor is already active. <p>The result of the method is an empty string.</p> <p>The complementary method is <b>disable</b>. The interogatory method for the current state is <b>active</b>.</p> </dd> 
<dt><b>objectName</b> <b>disable</b></dt> 
<dd>This method disables editing of the quadrilateral on the canvas. A call is ignored if the editor is already disabled. <p>The result of the method is an empty string.</p> <p>The complementary method is <b>enable</b>. The interogatory method for the current state is <b>active</b>.</p> </dd> 
<dt><b>objectName</b> <b>active</b></dt> 
<dd>This method queries the editor state. <p>The result of the method is a boolean value, <b>true</b> if the editor is active, and <b>false</b> otherwise, i.e. disabled.</p> <p>The methods to change the state are <b>enable</b> and <b>disable</b>.</p> </dd> 
<dt><b>objectName</b> <b>add</b> <i>x</i> <i>y</i></dt> 
<dd>This method programmatically adds a vertex at the specified location to the quadrilateral. <p>The result of the method is an empty string.</p> <p>Note that this method goes through the whole set of callbacks invoked when the user interactively creates a vertex, i.e. <b>-create-cmd</b>, and, more importantly, <b>-data-cmd</b>.</p> <p>This is the method through which to load the vertices of a pre-existing quadrilateral into an editor instance.</p> <p>Note that at most 4 vertices can be specified, and at least 4 must be specified for the quadrilateral to be complete.</p> </dd> 
<dt><b>objectName</b> <b>clear</b></dt> 
<dd>This method programmatically unset the quadrilateral in the editor. <p>The result of the method is an empty string.</p> <p>Note that this method goes through the same callback invoked when the user interactively removes a vertex, i.e. <b>-data-cmd</b>.</p> </dd>
</dl> <h2>OPTIONS</h2>
<p>The class command accepts the following options</p>
<dl> 
<dt><b>-convex</b> <i>boolean</i></dt> 
<dd>The value of this option is a boolean flag. When the flag is set the editor will accept only convex quadrilaterals and reject all operations which would result in a violation of convexity. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to <b>false</b>, i.e. acceptance of any quadrilateral.</p> </dd> 
<dt><b>-tag</b> <i>string</i></dt> 
<dd>The value of this option is the name of the canvas tag with which to identify all items of all quadrilateral managed by the editor. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to <b>QUADRILATERAL</b></p> </dd> 
<dt><b>-create-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when it has to create a new vertex. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to a command which will create a black-bordered blue circle of radius 3 centered on the location of the new point.</p> <p>The signature of this command prefix is</p> </dd>
</dl> <dl> 
<dt><b>createCmd</b> <i>canvas</i> <i>x</i> <i>y</i></dt> 
<dd>The result of the command prefix <i>must</i> be a list of the canvas items it created to represent the marker. Note here that the visual representation of a &quot;vertex&quot; may consist of multiple canvas items in an arbitrary shape.</dd>
</dl> <dl> 
<dt><b>-highlight-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when it has to (un)highlight a vertex. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to a command which will re-color the item to highlight in red (and restores the color for unhighlighting).</p> <p>The two signatures of this command prefix are</p> </dd>
</dl> <dl> 
<dt><b>highlightCmd</b> <b>on</b> <i>canvas</i> <i>item</i></dt> 
<dd> <p>This method of the command prefix has to perform whatever is needed to highlight the vertex the <i>item</i> is a part of (remember the note above about quadrilateral allowed to be constructed from multiple canvas items).</p> <p>The result of the command can be anything and will be passed as is as argument <i>state</i> to the <b>off</b> method.</p> </dd> 
<dt><b>highlightCmd</b> <b>off</b> <i>canvas</i> <i>state</i></dt> 
<dd> <p>This method is invoked to unhighlight a vertex described by the <i>state</i>, which is the unchanged result of the <b>on</b> method of the command prefix. The result of this method is ignored.</p> <p>Note any interaction between dragging and highlighting of quadrilateral is handled within the editor, and that the callback bears no responsibility for doing such.</p> </dd>
</dl> <dl> 
<dt><b>-data-cmd</b> <i>command-prefix</i></dt> 
<dd>The value of this option is a command prefix the editor will invoke when the quadrilateral was edited in some way. This is how the editor delegates the actual storage of quadrilateral information to an outside object. <p>This option can only be set at construction time.</p> <p>If not specified it defaults to an empty string and is ignored by the editor, i.e. not invoked.</p> <p>The signatures of this command prefix are</p> </dd>
</dl> <dl> 
<dt><b>dataCmd</b> <i>editorObj</i> <i>coordinates</i></dt> 
<dd>This callback is invoked when the quarilateral was changed either interactively, or programmatically. See instance method <b>add</b> for the latter. <p>The <i>editorObj</i> identifies the instance invoking the callback, whereas <i>coordinates</i> is a list of vertex locations, with each location a pair of x- and y-coordinates.</p> <p>The result of this method is ignored.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, concave, convex, editing, non-convex, quadrilateral</p>

---
title: "canvas::drag(3)"
name: "canvas-drag"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvas-drag/"
description: "canvas::drag – Manage the dragging of canvas items or item groups"
---

<p>canvas::drag – Manage the dragging of canvas items or item groups</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require canvas::drag ?0.1?</p><p>::canvas::drag on canvas tagOrId cmd option...</p><p>::canvas::drag off canvas tagOrId</p><p>::canvas::drag item canvas tagOrId option...</p><p>::canvas::drag group canvas tagOrId cmd option...</p><p>{*}cmd start canvas item</p><p>{*}cmd move canvas clientdata dx dy</p><p>{*}cmd done canvas clientdata</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides utility commands to setup and rmeove dragging of items or item groups on a canvas, hiding all complexity regarding bindings from the user.</p> <h2>API</h2>
<dl> 
<dt><b>::canvas::drag</b> <b>on</b> <i>canvas</i> <i>tagOrId</i> <i>cmd</i> <i>option</i>...</dt> 
<dd>This command initializes item dragging on the <i>canvas</i> widget, with the items used as drag handles identified by <i>tagOrId</i>. The command prefix <i>cmd</i>, invoked for drag start and movement, is responsible for the initialization and actual execution of the drag operation. <p>The signature of the command prefix is described later, in section <b>Drag callback</b>.</p> <p>Similarly, the accepted options and their values are described in section <b>Options</b></p> <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::canvas::drag</b> <b>off</b> <i>canvas</i> <i>tagOrId</i></dt> 
<dd>This command removes any drag operation set on the items of canvas <i>canvas</i> identified by <i>tagOrId</i>. <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::canvas::drag</b> <b>item</b> <i>canvas</i> <i>tagOrId</i> <i>option</i>...</dt> 
<dd>This is a convenience command wrapped around method <b>on</b> (see above) to drag single items of the <i>canvas</i> widget, identified by <i>tagOrId</i>. <p>It uses an internal standard callback for this.</p> <p>The result of the command is the empty string.</p> </dd> 
<dt><b>::canvas::drag</b> <b>group</b> <i>canvas</i> <i>tagOrId</i> <i>cmd</i> <i>option</i>...</dt> 
<dd>This is a convenience command wrapped around method <b>on</b> (see above) to drag single items of the <i>canvas</i> widget, identified by <i>tagOrId</i>. <p>It uses an internal standard callback for this. The callback <i>cmd</i> specified has the same signature as the <b>Drag callback</b>, except that</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The <b>move</b> method is not invoked.</dd> 
<dt>[2]</dt> 
<dd>The result of the <b>start</b> method <i>has to be</i> a canvas tag refering to the whole group of items to move. In other words, it must convert from drag handle (item id) to dragged groupt (tag).</dd>
</dl> <p>The result of the command is the empty string.</p> <h3>DRAG CALLBACK</h3>
<p>The drag callback is a command prefix invoked in the following two ways:</p>
<dl> 
<dt><b>{*}cmd</b> <b>start</b> <i>canvas</i> <i>item</i></dt> 
<dd>This form is invoked when has initiated dragging using drag handle identified by the canvas <i>item</i> id. The callback now has to perform anything necessary for its type of drag operation. <p>The result of the command can be anything. It is stored by the system as client information and passed unchanged to the movement callback for its use. In this manner the drag callback is able to maintain custom state from start to movement.</p> </dd> 
<dt><b>{*}cmd</b> <b>move</b> <i>canvas</i> <i>clientdata</i> <i>dx</i> <i>dy</i></dt> 
<dd>This form is invoked when the mouse moved during a drag operation. It is invoked with the client data from the start callback (or the previous move callback) and the distances the mouse has traveled in horizontal and vertical directions. <p>The result of the command can be anything. It is stored by the system as client information and passed unchanged to the next movement callback for its use. In this manner the drag callback is able to maintain custom state from movement to movement.</p> </dd> 
<dt><b>{*}cmd</b> <b>done</b> <i>canvas</i> <i>clientdata</i></dt> 
<dd>This form is invoked when the drag operation ends. It is invoked with the client data from the last movement callback (or start callback if there had been no motion). <p>The result of the command is ignored.</p> </dd>
</dl> <h3>OPTIONS</h3>
<p>The commands to create drag operations (<b>on</b>, <b>item</b>, and <b>group</b>) all accept the following options to configure the new drag.</p>
<dl> 
<dt><b>-event</b> <i>spec</i></dt> 
<dd>The value of this option specifies the mouse button used to initiate the drag operation, and the keyboard modifier, if any. Examples of specifications: <p>To initiate a drag operation by pressing mouse button 3 on a drag handle, use:</p> </dd>
</dl> <pre> -event 3</pre> <dl> 
 
<dd>This is the default as well, if the option is not specified. <p>To initiate a drag operation by pressing mouse button 2 on a drag handle while holding down the Control key, use:</p> </dd>
</dl> <pre> -event Control-2</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>canvas</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, dragging</p>

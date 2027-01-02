---
title: "crosshair(3)"
name: "crosshair"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crosshair/"
description: "crosshair – Crosshairs for Tk canvas"
---

<p>crosshair – Crosshairs for Tk canvas</p> <h2>SYNOPSIS</h2>
<p>package require Tcl ?8.4?</p><p>package require Tk ?8.4?</p><p>package require crosshair ?1.2.1?</p><p>crosshair::crosshair w ?arg...?</p><p>crosshair::off w</p><p>crosshair::configure w ?arg...?</p><p>crosshair::track on w cmdprefix</p><p>crosshair::track off w</p><p>crosshair::bbox_add w bbox</p><p>crosshair::bbox_remove token</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>crosshair</b> package provides commands to (de)activate and track crosshairs on canvas widgets.</p> <h2>API</h2>
<p>The following commands are exported to the public:</p>
<dl> 
<dt><b>crosshair::crosshair</b> <i>w</i> ?<i>arg</i>...?</dt> 
<dd>This command activates the display of a pair of cross-hairs for the canvas widget <i>w</i>. The cross-hairs track the pointing device. The result of the command is the empty string. <p>All arguments after the widget <i>w</i> are treated as options as for a canvas line item in <i>w</i>. Of particular interest are <b>-fill</b> and <b>-dash</b>.</p> </dd> 
<dt><b>crosshair::off</b> <i>w</i></dt> 
<dd>This command removes the cross-hairs from the canvas widget <i>w</i>. Nothing is done if the widget had no cross-hairs. The result of the command is the empty string.</dd> 
<dt><b>crosshair::configure</b> <i>w</i> ?<i>arg</i>...?</dt> 
<dd>This command changes the appearance of the cross-hairs in the canvas widget <i>w</i>. It is an error to call it for a canvas which has no cross-hairs. <p>All arguments after the widget <i>w</i> are treated as options as for a canvas line item in <i>w</i>. Of particular interest are <b>-fill</b> and <b>-dash</b>.</p> <p>The result of the command are the current configuration settings.</p> </dd> 
<dt><b>crosshair::track</b> <b>on</b> <i>w</i> <i>cmdprefix</i></dt> 
<dd>This command activates reporting of the location of the cross-hairs in the canvas widget <i>w</i>. It is an error to use this command for a canvas which has no cross-hairs. The result of the command is the empty string. <p>After the invokation of this command the specified command prefix <i>cmdprefix</i> will be called whenever the mouse moves within the canvas, with 7 arguments. These are, in order:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The widget <i>w</i></dd> 
<dt>[2]</dt> 
<dd>The x-location of the cross-hairs, in pixels.</dd> 
<dt>[3]</dt> 
<dd>The y-location of the cross-hairs, in pixels.</dd> 
<dt>[4]</dt> 
<dd>The x-location of the top-left corner of the viewport, in pixels.</dd> 
<dt>[5]</dt> 
<dd>The y-location of the top-left corner of the viewport, in pixels.</dd> 
<dt>[6]</dt> 
<dd>The x-location of the bottom-right corner of the viewport, in pixels.</dd> 
<dt>[7]</dt> 
<dd>The y-location of the bottom-right corner of the viewport, in pixels.</dd>
<dd>A previously existing callback for <i>w</i> will be disabled. I.e. per canvas widget with cross-hairs only one callback reporting their location is possible.</dd></dl>
<dl> 
<dt><b>crosshair::track</b> <b>off</b> <i>w</i></dt> 
<dd>This command disables the reporting of the location of the cross-hairs in the canvas widget <i>w</i>. It is an error to use this command for a canvas which has no cross-hairs. The result of the command is the empty string.</dd> 
<dt><b>crosshair::bbox_add</b> <i>w</i> <i>bbox</i></dt> 
<dd>This command adds a bounding box to the crosshairs for canvas <i>w</i>. The crosshairs will only be active within that area. <p>The result of the command is a token with which the bounding box can be removed again, see <b>crosshair::bbox_remove</b> below.</p> <p>The bounding box <i>bbox</i> is specified thorugh a list of 4 values, the lower left and upper right corners of the box. The order of values in the list is:</p> </dd>
</dl> <pre>llx lly urx ury</pre> <p>Note that this command can be used multiple times, each call adding one more bounding box. In such a case the visible area is the <i>union</i> of all the specified bounding boxes.</p>
<dl> 
<dt><b>crosshair::bbox_remove</b> <i>token</i></dt> 
<dd>This command removes the bounding box specified by the <i>token</i> (a result of <b>crosshair::bbox_add</b>) from the crosshairs for its canvas widget.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tklib :: crosshair</i> of the <i>Tcllib SF Trackers</i> [http://sourceforge.net/tracker/?group_id=12883]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>crosshair</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>canvas, cross-hairs, location, tracking, viewport</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2003 Kevin Kenny
Copyright (c) 2008 (docs) Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
Copyright (c) 2013 Frank Gover, Andreas Kupries
</pre>

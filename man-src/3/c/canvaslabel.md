---
title: "canvasLabel(3)"
name: "canvaslabel"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canvaslabel/"
description: "canvasLabel – tkpiechart canvas label class"
---

<p>canvasLabel – tkpiechart canvas label class</p> <h2>SYNOPSIS</h2>
<p>package require stooop 4.1</p><p>package require switched 2.2</p><p>package require tkpiechart 6.6</p><p>stooop::new canvasLabel canvas ?options?</p><p>switched::configure canvasLabelObject ?options?</p><p>switched::cget canvasLabelObject option</p><p>stooop::delete canvasLabelObject</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The canvasLabel class brings some Tk label widget functionality to the canvas text item, such as a background and a border.</p>
<p>The canvasLabel is built with a bullet rectangle on the left side of the text. The relief changes according to the select state, with a traditionally sunken relief when selected.</p>
<p>The label has a specific tag, which can be used to retrieve the coordinates of the object or move it, thanks to the canvas facilities.</p>
<dl> 
<dt><b>stooop::new</b> <b>canvasLabel</b> <i>canvas</i> ?options?</dt> 
<dd>Creates a canvasLabel object in the specified Tk canvas. The canvasLabel object identifier is returned (referred to as <i>canvasLabelObject</i> in this document).</dd> 
<dt><b>switched::configure</b> <i>canvasLabelObject</i> ?options?</dt> 
<dd>Configures a canvasLabel object or returns all the options with their current values if no options are passed as parameters.</dd> 
<dt><b>switched::cget</b> <i>canvasLabelObject</i> <i>option</i></dt> 
<dd>Returns an option value for the specified canvasLabel object.</dd> 
<dt><b>stooop::delete</b> <i>canvasLabelObject</i></dt> 
<dd>Deletes the specified canvasLabel object.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-anchor</b> value</dt> 
<dd>Specifies the anchor position of the rectangle and the text, relative to the positioning point. The behavior is similar to the <b>-anchor</b> option of the <b>canvas</b> <i>text</i> item, except that the rectangle is taken into account. The default is <i>center</i>.</dd> 
<dt><b>-background</b> color</dt> 
<dd>Specifies the background color of the bullet rectangle, as in the <b>-fill</b> option of the <b>canvas</b> <i>rectangle</i> item. The default is transparent (empty string).</dd> 
<dt><b>-bordercolor</b> color</dt> 
<dd>Specifies the border color of the rectangle, as in the <b>-outline</b> option of the <b>canvas</b> <i>rectangle</i> item. The default is black.</dd> 
<dt><b>-borderwidth</b> value</dt> 
<dd>Specifies the border width of the rectangle, as in the <b>-width</b> option of the <b>canvas</b> <i>rectangle</i> item. By default, the width is 1 pixel, which is the minimum width.</dd> 
<dt><b>-bulletwidth</b> value</dt> 
<dd>Specifies the width of the rectangle placed to the left of the text. Defaults to <i>10</i>.</dd> 
<dt><b>-font</b> value</dt> 
<dd>Specifies the font of the text, as in the <b>-font</b> option of the <b>canvas</b> <i>text</i> item. The default is system dependent.</dd> 
<dt><b>-foreground</b> color</dt> 
<dd>Specifies the color of the text, as in the <b>-fill</b> option of the <b>canvas</b> <i>text</i> item. The default is black.</dd> 
<dt><b>-justify</b> value</dt> 
<dd>Specifies how to justify the text, as in the <b>-justify</b> option of the <b>canvas</b> <i>text</i> item. The default is <i>left</i>.</dd> 
<dt><b>-minimumwidth</b> value</dt> 
<dd>The total label width will not go below the specified value, but may be larger if the label text requires it.</dd> 
<dt><b>-padding</b> value</dt> 
<dd>Specifies how much space to leave between the text and the closest rectangle edge. Units are identical to those specified in the <b>canvas</b> <i>COORDINATES</i> manual section.</dd> 
<dt><b>-scale</b> list</dt> 
<dd>List of 2 floating point numbers used to set the scaling factor in the x and y axis. Scaling is applied immediately and defaults to 1.</dd> 
<dt><b>-select</b> boolean</dt> 
<dd>Sets the label state.</dd> 
<dt><b>-selectrelief</b> value</dt> 
<dd>Either <i>flat</i>, <i>raised</i> or <i>sunken</i>. Specifies the 3D effect desired for the text area when the label is selected.</dd> 
<dt><b>-stipple</b> bitmap</dt> 
<dd>Specifies the stipple pattern filling the rectangle, as in the <b>-stipple</b> option of the <b>canvas</b> <i>rectangle</i> item. There is no bitmap by default.</dd> 
<dt><b>-text</b> text</dt> 
<dd>Specifies the string to be displayed in the text area, as in the <b>-text</b> option of the <b>canvas</b> <i>text</i> item. The default is an empty string.</dd> 
<dt><b>-textbackground</b> color</dt> 
<dd>Specifies the color of the text area background.</dd> 
<dt><b>-width</b> value</dt> 
<dd>Specifies a maximum line length for the text, as in the <b>-width</b> option of the <b>canvas</b> <i>text</i> item. The default is <i>0</i>.</dd>
</dl> <h2>TAGS</h2>
<p>The labeler has the following specific tag (see the <b>canvas</b> manual page <i>ITEM IDS AND TAGS</i> section for more information):</p>
<dl> 
<dt>•</dt> 
<dd>canvasLabel(canvasLabelObject)</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tkpiechart</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>SEE ALSO</h2>
<p>pie, pieBoxLabeler, piePeripheralLabeler</p> <h2>KEYWORDS</h2>
<p>canvas, labeler, pie, slice</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2004 Jean-Luc Fontaine &lt;jfontain@free.fr&gt;
</pre>

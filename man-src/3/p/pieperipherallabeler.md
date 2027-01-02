---
title: "piePeripheralLabeler(3)"
name: "pieperipherallabeler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pieperipherallabeler/"
description: "piePeripheralLabeler – tkpiechart pie peripheral style labeler class"
---

<p>piePeripheralLabeler – tkpiechart pie peripheral style labeler class</p> <h2>SYNOPSIS</h2>
<p>stooop::new piePeripheralLabeler canvas ?options?</p><p>switched::configure piePeripheralLabelerObject ?options?</p><p>switched::cget piePeripheralLabelerObject option</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The pie peripheral style labeler object is used as a slice label placer for a <b>pie</b> object and is passed to the pie constructor via its <b>-labeler</b> option (see the <b>pie</b> class manual).</p>
<p>The slice description text labels are arranged in 2 columns below the pie graphics, whereas the slice values are placed next to the slice and actually follow the slice as the pie is updated. Each description label text is placed to the right of a rectangle, the background color of which matches its corresponding slice. Each description label is actually a canvasLabel object.</p>
<p>There is no need to delete a <b>piePeripheralLabeler</b> object as it is automatically handled by the pie class.</p>
<dl> 
<dt><b>stooop::new</b> <b>piePeripheralLabeler</b> <i>canvas</i> ?options?</dt> 
<dd>Creates a piePeripheralLabeler object in the specified Tk canvas. The piePeripheralLabeler object identifier is returned (refered to as <i>piePeripheralLabelerObject</i> in this document).</dd> 
<dt><b>switched::configure</b> <i>piePeripheralLabelerObject</i> ?options?</dt> 
<dd>Configures a piePeripheralLabeler object or returns all the options with their current values if no options are passed as parameters.</dd> 
<dt><b>switched::cget</b> <i>piePeripheralLabelerObject</i> <i>option</i></dt> 
<dd>Returns an option value for the specified piePeripheralLabeler object.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-font</b> value</dt> 
<dd>Specifies a font for the slice labels. If not specified, the default font is system dependent.</dd> 
<dt><b>-justify</b> value</dt> 
<dd>Specifies how to justify labels within their own column. Must be one of <i>left</i>, <i>center</i> or <i>right</i>. Defaults to <i>left</i>. For example, if justification is <i>right</i>, all column labels right edges are aligned.</dd> 
<dt><b>-offset</b> value</dt> 
<dd>Specifies the distance between the pie graphics and the closest slice label. This value may be specified in any of the forms described in the <b>canvas</b> <i>COORDINATES</i> manual section.</dd> 
<dt><b>-smallfont</b></dt> 
<dd>Specifies a font for the slice values. It is usually a small font in order to avoid values overlapping when 2 slices are very close to each other. If not specified, the description label font (<b>-font</b> option) is used.</dd> 
<dt><b>-widestvaluetext</b></dt> 
<dd>Specifies a string of maximum width for slice values (placed around the pie next to the slices), so that enough room is allocated for these value labels when the pie width and height are set. It defaults to 00.0. For example, it could be set to &quot;00.00 %&quot;.</dd>
</dl> <h2>TAGS</h2>
<p>The labeler has the following specific tag (see the <b>canvas</b> manual page <i>ITEM IDS AND TAGS</i> section for more information):</p>
<dl> 
<dt>•</dt> 
<dd>piePeripheralLabeler(piePeripheralLabelerObject)</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tkpiechart</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>SEE ALSO</h2>
<p>canvasLabel, pie, pieBoxLabeler</p> <h2>KEYWORDS</h2>
<p>canvas, labeler, pie, slice</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2004 Jean-Luc Fontaine &lt;jfontain@free.fr&gt;
</pre>

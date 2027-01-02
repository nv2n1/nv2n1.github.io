---
title: "pieBoxLabeler(3)"
name: "pieboxlabeler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pieboxlabeler/"
description: "pieBoxLabeler – tkpiechart pie box style labeler class"
---

<p>pieBoxLabeler – tkpiechart pie box style labeler class</p> <h2>SYNOPSIS</h2>
<p>stooop::new pieBoxLabeler canvas ?options?</p><p>switched::configure pieBoxLabelerObject ?options?</p><p>switched::cget pieBoxLabelerObject option</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The pie box style labeler object is used as a slice label placer for a <b>pie</b> object and is passed to the pie constructor via its <b>-labeler</b> option (see the <b>pie</b> class manual).</p>
<p>The labels are arranged in 2 columns below the pie graphics. Each label text is placed to the right of a rectangle, the background color of which matches its corresponding slice. The slice share value is placed to the right of the label text, separated by a semicolon. Each label is actually a canvasLabel object (see the <b>canvasLabel</b> class manual for further information).</p>
<p>There is no need to delete a <b>pieBoxLabeler</b> object as it is automatically handled by the pie class.</p>
<dl> 
<dt><b>stooop::new</b> <b>pieBoxLabeler</b> <i>canvas</i> ?options?</dt> 
<dd>Creates a pieBoxLabeler object in the specified Tk canvas. The pieBoxLabeler object identifier is returned (referred to as <i>pieBoxLabelerObject</i> in this document).</dd> 
<dt><b>switched::configure</b> <i>pieBoxLabelerObject</i> ?options?</dt> 
<dd>Configures a pieBoxLabeler object or returns all the options with their current values if no options are passed as parameters.</dd> 
<dt><b>switched::cget</b> <i>pieBoxLabelerObject</i> <i>option</i></dt> 
<dd>Returns an option value for the specified pieBoxLabeler object.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-font</b> value</dt> 
<dd>Specifies a font for the slice labels. If not specified, the default font is system dependent.</dd> 
<dt><b>-justify</b> value</dt> 
<dd>Specifies how to justify labels within their own column. Must be one of <i>left</i>, <i>center</i> or <i>right</i>. Defaults to <i>left</i>. For example, if justification is <i>right</i>, all column labels right edges are aligned.</dd> 
<dt><b>-offset</b> value</dt> 
<dd>Specifies the distance between the pie graphics and the closest slice label. This value may be specified in any of the forms described in the <b>canvas</b> <i>COORDINATES</i> manual section.</dd>
</dl> <h2>TAGS</h2>
<p>The labeler has the following specific tag (see the <b>canvas</b> manual page <i>ITEM IDS AND TAGS</i> section for more information):</p>
<dl> 
<dt>•</dt> 
<dd>pieBoxLabeler(pieBoxLabelerObject)</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tkpiechart</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>SEE ALSO</h2>
<p>canvasLabel, pie, piePeripheralLabeler</p> <h2>KEYWORDS</h2>
<p>canvas, labeler, pie, slice</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 1995-2004 Jean-Luc Fontaine &lt;jfontain@free.fr&gt;
</pre>

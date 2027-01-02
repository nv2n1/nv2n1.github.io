---
title: "widget_toolbar(3)"
name: "widget_toolbar"
section: "3"
letter: "w"
url: "/docs/linux/man/3-widget_toolbar/"
description: "widget_toolbar – Toolbar Megawidget"
---

<p>widget_toolbar – Toolbar Megawidget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require Tk 8.4</p><p>package require widget ?3.0?</p><p>package require widget::toolbar ?1.0?</p><p>widget::toolbar pathname ?options?</p><p>getframe</p><p>add ?item? ?args?</p><p>delete item1 ?item2? ?...?</p><p>itemcget symbol option</p><p>itemconfigure symbol ?args?</p><p>items ?pattern?</p><p>remove ?-destroy? item1 ?item2? ?...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a toolbar megawidget (snidget). It makes use of the Tile/Ttk themed widget set.</p>
<dl> 
<dt><b>widget::toolbar</b> <i>pathname</i> ?options?</dt> 
 
<dt>getframe</dt> 
 
<dt>add ?item? ?args?</dt> 
 
<dt>delete item1 ?item2? ?...?</dt> 
 
<dt>itemcget symbol option</dt> 
 
<dt>itemconfigure symbol ?args?</dt> 
 
<dt>items ?pattern?</dt> 
 
<dt>remove ?-destroy? item1 ?item2? ?...?</dt> 

</dl> <h2>WIDGET OPTIONS</h2>
<dl> 
<dt><b>-ipad</b></dt> 
 
<dt><b>-pad</b></dt> 
 
<dt><b>-separator</b></dt> 

</dl> <h2>ITEM OPTIONS</h2>
<dl> 
<dt><b>-pad</b></dt> 
 
<dt><b>-separator</b></dt> 
 
<dt><b>-sticky</b></dt> 
 
<dt><b>-weight</b></dt> 

</dl> <h2>EXAMPLE</h2> <pre>package require widget::toolbar ; # or widget::all
set t [widget::toolbar .t]
pack $t -fill x -expand 1
$t add button [button .b -text foo]
$t add separator -pad {2 4}
$t add button [button .c -text bar]
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>widget::toolbar</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>megawidget, snit, toolbar, widget</p> <h2>CATEGORY</h2>
<p>Widget</p>

---
title: "tixUtils(3)"
name: "tixutils"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixutils/"
description: "tixUtils – Utility commands in Tix."
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixUtils - Utility commands in Tix.</p> <h2>SYNOPSIS</h2>
<pre><code>tixDescendants pathName
tixDisableAll pathName
tixEnableAll pathName
tixPushGrab ?-global? window
tixPopGrab</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>tixDescendants</b> <i>pathName</i></dt> 
<dd>Returns a list of all the descendant widgets of <i>pathName</i> plus <i>pathName</i> itself.</dd> 
<dt><b>tixDisableAll</b> <i>pathName</i></dt> 
<dd>Disables <i>pathName</i> and all its descendants.</dd> 
<dt><b>tixEnableAll</b> <i>pathName</i></dt> 
<dd>Enables <i>pathName</i> and all its descendants.</dd> 
<dt><b>tixPushGrab</b> ?<i>-global</i>? <i>window</i></dt> 
<dd>The <b>tixPushGrab</b> and <b>tixPopGrab</b> commands allows you to perform &quot;cascade-grabbing&quot;. <b>tixPushGrab</b> calls the <b>grab(n)</b> command on <i>window</i> and saves <i>window</i> on a grabbing stack.</dd> 
<dt><b>tixPopGrab</b></dt> 
<dd><b>tixPopGrab</b> pops the top-most element from the grabbing stack and release its grab. If the grabbing stack is not empty, then <b>tixPopGrab</b> will execute grab(n) on the current top-most element in the grabbing stack.</dd>
</dl> <h2>NOTES</h2>
<p>Some Tix widgets (for example, tixComboBox and tixPanedWindow) grabs the screen on certain occasions using <b>tixPushGrab</b> and <b>tixPopGrab</b>. Therefore, if you need to grab the screen when these widgets are present, you should also call <b>tixPushGrab</b> and <b>tixPopGrab</b> in place of the Tk <b>grab</b> and <b>grab release</b> commands. Otherwise, the behavior of these widgets may be undefined.</p> <h2>KEYWORDS</h2>
<p>Tix(n), grab(n)</p>

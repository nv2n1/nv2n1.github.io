---
title: "tixNBFrame(3)"
name: "tixnbframe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixnbframe/"
description: "tixNBFrame – Create and manipulate Tix NoteBook Frame widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixNBFrame - Create and manipulate Tix NoteBook Frame widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixNBFrame pathName ?options? -background -borderWidth -cursor -disabledForeground -foreground -font -height -highlightColor -highlightThickness -relief -takeFocus -width</code></pre><h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-backpagecolor</b> <i>backPageColor</i>] Specifies the color for the extra space on the row of tabs which is not covered by any page tabs. [<b>-focuscolor</b> <i>focusColor</i>] Specifies the color for the focus highlight. [<b>-inactivebackground</b> <i>inactiveBackground</i>] Specifies the color for the inactive tabs (the active tab always have the same background color as the notebook). [<b>-tabpadx</b> <i>tabPadX</i>] The horizontal padding around the text labels on the page tabs. [<b>-tabpady</b> <i>tabPadY</i>] The vertical padding around the text labels on the page tabs.</p> <h2>DESCRIPTION</h2>
<p>The NBFrame widget is used privately inside the <b>TixNoteBook(n)</b> widget to display the page tabs. The application programmer should never create a NBFrame widget directly. The sole purpose of this maual page is to describe the options that can be used to configure the appearance of the TixNoteBook widget.</p>
<p>The name of the NBFrame subwidget inside the TixNoteBook widget is called <b>nbframe</b>. It can be accessed using the <b>subwidget</b> command of the TixNoteBook widget or the <b>-options</b> switch. See below for an example.</p> <h2>EXAMPLE</h2>
<p>set nb [tixNoteBook .nb -options { <br/> nbframe.BackPageColor gray60 }] $nb subwidget nbframe config -font fixed</p>
<p>$nb add page1 -label &quot;Page1&quot; set page [$nb subwidget page1] button $page.b1 pack $page.b1</p>
<p>pack $nb -expand yes -fill both</p> <h2>KEYWORDS</h2>
<p>Tix(n), tixNoteBook(n)</p>

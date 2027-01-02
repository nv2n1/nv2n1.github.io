---
title: "swaplist(3)"
name: "swaplist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swaplist/"
description: "swaplist – A dialog which allows a user to move options between two lists"
---

<p>swaplist – A dialog which allows a user to move options between two lists</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require Tk 8.4</p><p>package require swaplist ?0.1?</p><p>::swaplist::swaplist pathName variable completeList selectedList ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a dialog which consists of 2 listboxes, along with buttons to move items between them and reorder the right list.</p>
<dl> 
<dt><b>::swaplist::swaplist</b> <i>pathName</i> <i>variable</i> <i>completeList</i> <i>selectedList</i> ?options?</dt> 
<dd>Creates a dialog which presents the user with a pair of listboxes. Items are selected by using the buttons to move them to the right list. The contents of the right list are put in the <i>variable</i> upon closure of the dialog. The command returns a boolean indicating if the user pressed OK or not. If -geometry is not specified, the dialog is centered in its parent toplevel unless its parent is . in which case the dialog is centered in the screen. <p>Options:</p> </dd>
</dl> <dl> 
<dt><b>-embed</b></dt> 
<dd>if this flag is supplied, the procedure will create a swaplist widget named <i>pathName</i>, with the <i>variable</i> set as the listvariable for the right side listbox. This flag will also cause the -title and -geometry flags to be ignored.</dd> 
<dt><b>-reorder</b></dt> 
<dd>boolean specifying if buttons allowing the user to change the order of the right listbox should appear or not. defaults to true</dd> 
<dt><b>-title</b></dt> 
<dd>sets the title of the dialog window. defaults to &quot;Configuration&quot;</dd> 
<dt><b>-llabel</b></dt> 
<dd>sets the heading above the left list. defaults to &quot;Available:&quot;</dd> 
<dt><b>-rlabel</b></dt> 
<dd>sets the heading above the right list. defaults to &quot;Selected:&quot;</dd> 
<dt><b>-lbuttontext</b></dt> 
<dd>sets the text on the &quot;move left&quot; button. defaults to &quot;&lt;&lt;&quot;</dd> 
<dt><b>-rbuttontext</b></dt> 
<dd>sets the text on the &quot;move right&quot; button. defaults to &quot;&gt;&gt;&quot;</dd> 
<dt><b>-ubuttontext</b></dt> 
<dd>sets the text on the &quot;move up&quot; button. defaults to &quot;Move Up&quot;</dd> 
<dt><b>-dbuttontext</b></dt> 
<dd>sets the text on the &quot;move down&quot; button. defaults to &quot;Move Down&quot;</dd> 
<dt><b>-geometry</b></dt> 
<dd>sets the geometry of the dialog window.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require swaplist
namespace import swaplist::*
if {[swaplist .slist opts &quot;1 2 3 4 5 6 7 8 9&quot; &quot;1 3 5&quot;]} {
    puts &quot;user chose numbers: $opts&quot;
}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>swaplist</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>dialog, disjointlistbox, listbox</p> <h2>CATEGORY</h2>
<p>Widget</p>

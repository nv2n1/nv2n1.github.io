---
title: "xmmenuposition(3)"
name: "xmmenuposition"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmenuposition/"
description: "XmMenuPosition – A RowColumn function that positions a Popup menu pane \"XmMenuPosition\" \"RowColumn functions\" \"XmMenuPosition\""
---

<p><b>XmMenuPosition</b> – A RowColumn function that positions a Popup menu pane &quot;XmMenuPosition&quot; &quot;RowColumn functions&quot; &quot;XmMenuPosition&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
void XmMenuPosition(
Widget menu,
XButtonPressedEvent * event);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMenuPosition</b> positions a Popup menu pane using the information in the specified event. Unless an application is positioning the menu pane itself, it must first invoke this function before managing the PopupMenu. The <i>x_root</i> and <i>y_root</i> fields in the specified X event are used to determine the menu position.</p>
<dl> 
<dt><i>menu</i></dt> 
<dd>Specifies the PopupMenu to be positioned</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the event passed to the action procedure which manages the PopupMenu</dd>
</dl>
<p>Which corner of the PopupMenu is positioned at the <i>x_root</i> and <i>y_root</i> depends on the <b>XmNlayoutDirection</b> resource of the widget from which popup occurs.</p>
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>

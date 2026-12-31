---
title: "xmgetpostedfromwidget(3)"
name: "xmgetpostedfromwidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmgetpostedfromwidget/"
description: "XmGetPostedFromWidget – A RowColumn function that returns the widget from which a menu was posted \"XmGetPostedFromWidget\" \"RowColumn functions\" \"XmGetPostedFromWidget\""
---

<p><b>XmGetPostedFromWidget</b> – A RowColumn function that returns the widget from which a menu was posted &quot;XmGetPostedFromWidget&quot; &quot;RowColumn functions&quot; &quot;XmGetPostedFromWidget&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmGetPostedFromWidget(
Widget menu);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmGetPostedFromWidget</b> returns the widget from which a menu was posted. For torn-off menus, this function returns the widget from which the menu was originally torn. An application can use this routine during the activate callback to determine the context in which the menu callback should be interpreted.</p>
<dl> 
<dt><i>menu</i></dt> 
<dd>Specifies the widget ID of the menu</dd>
</dl>
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the widget from which the menu was posted. If the menu is a Popup Menu, the returned widget is the widget from which the menu was popped up. If the menu is a Pulldown Menu, the returned widget is the MenuBar or OptionMenu from which the widget was pulled down.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p>

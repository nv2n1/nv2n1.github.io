---
title: "xmdropsitequerystackingorder(3)"
name: "xmdropsitequerystackingorder"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdropsitequerystackingorder/"
description: "XmDropSiteQueryStackingOrder – A Drag and Drop function that returns the parent, a list of children, and the number of children for a specified widget \"XmDropSiteQueryStacking\\%Order\" \"Drag and Drop functions\"..."
---

<p><b>XmDropSiteQueryStackingOrder</b> – A Drag and Drop function that returns the parent, a list of children, and the number of children for a specified widget &quot;XmDropSiteQueryStacking\%Order&quot; &quot;Drag and Drop functions&quot; &quot;XmDropSiteQueryStacking\%Order&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/DragDrop.h&gt;
Status XmDropSiteQueryStackingOrder(
Widget widget,
Widget *parent_return,
Widget **child_returns,
Cardinal *num_child_returns);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDropSiteQueryStackingOrder</b> obtains the parent, a list of children registered as drop sites, and the number of children registered as drop sites for a given widget. The children are listed in current stacking order, from bottom-most (first child) to the top-most (last child). This function allocates memory for the returned data that must be freed by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget ID. For this widget, you obtain the list of its children, its parent, and the number of children.</dd> 
<dt><i>parent_return</i></dt> 
<dd>Returns the widget ID of the drop site parent of the specified widget.</dd> 
<dt><i>child_returns</i></dt> 
<dd>Returns a pointer to the list of drop site children associated with the specified widget. The function allocates memory to hold the list. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XtFree</b>.</dd> 
<dt><i>num_child_returns</i></dt> 
<dd>Returns the number of drop site children for the specified widget.</dd>
</dl>
<p>For a complete definition of DropSite and its associated resources, see <b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns 0 (zero) if the routine fails; returns a nonzero value if it succeeds.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmdropsite/">XmDropSite</a></b>(3) and <b><a href="/docs/linux/man/3-xmdropsiteconfigurestackingorder/">XmDropSiteConfigureStackingOrder</a></b>(3).</p>

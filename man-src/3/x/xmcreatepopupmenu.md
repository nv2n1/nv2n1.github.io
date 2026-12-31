---
title: "xmcreatepopupmenu(3)"
name: "xmcreatepopupmenu"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatepopupmenu/"
description: "XmCreatePopupMenu – A RowColumn widget convenience creation function \"XmCreatePopupMenu\" \"creation functions\" \"XmCreatePopupMenu\""
---

<p><b>XmCreatePopupMenu</b> – A RowColumn widget convenience creation function &quot;XmCreatePopupMenu&quot; &quot;creation functions&quot; &quot;XmCreatePopupMenu&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreatePopupMenu(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreatePopupMenu</b> creates an instance of a RowColumn widget of type <b>XmMENU_POPUP</b> and returns the associated widget ID. When this function is used to create the Popup menu pane, a MenuShell widget is automatically created as the parent of the menu pane. The parent of the MenuShell widget is the widget indicated by the <i>parent</i> parameter.</p>
<p><b>XmCreatePopupMenu</b> is provided as a convenience function for creating RowColumn widgets configured to operate as Popup menu panes and is not implemented as a separate widget class.</p>
<p>The PopupMenu is used as the first menu pane within a PopupMenu system; all other menu panes are of the Pulldown type. A Popup menu pane displays a 3-D shadow, unless the feature is disabled by the application. The shadow appears around the edge of the menu pane.</p>
<p>The Popup menu pane must be created as the child of a MenuShell widget in order to function properly when it is incorporated into a menu. If the application uses this convenience function for creating a Popup menu pane, the MenuShell is automatically created as the real parent of the menu pane. If the application does not use this convenience function to create the RowColumn to function as a Popup menu pane, it is the application's responsibility to create the MenuShell widget.</p>
<p>To access the PopupMenu, the application must first position the widget using the <b>XmMenuPosition</b> function and then manage it using <b>XtManageChild</b>.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>Popup menu panes support tear-off capabilities for tear-off menus through <b>XmRowColumn</b> resources. For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcreatesimplepopupmenu/">XmCreateSimplePopupMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmmenuposition/">XmMenuPosition</a></b>(3), <b><a href="/docs/linux/man/3-xmmenushell/">XmMenuShell</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimplepopupmenu/">XmVaCreateSimplePopupMenu</a></b>(3).</p>

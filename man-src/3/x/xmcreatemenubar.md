---
title: "xmcreatemenubar(3)"
name: "xmcreatemenubar"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatemenubar/"
description: "XmCreateMenuBar – A RowColumn widget convenience creation function \"XmCreateMenuBar\" \"creation functions\" \"XmCreateMenuBar\""
---

<p><b>XmCreateMenuBar</b> – A RowColumn widget convenience creation function &quot;XmCreateMenuBar&quot; &quot;creation functions&quot; &quot;XmCreateMenuBar&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RowColumn.h&gt;
Widget XmCreateMenuBar(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateMenuBar</b> creates an instance of a RowColumn widget of type <b>XmMENU_BAR</b> and returns the associated widget ID. It is provided as a convenience function for creating RowColumn widgets configured to operate as a MenuBar and is not implemented as a separate widget class.</p>
<p>The MenuBar widget is generally used for building a Pulldown menu system. Typically, a MenuBar is created and placed along the top of the application window, and several CascadeButtons are inserted as the children. Each of the CascadeButtons has a Pulldown menu pane associated with it. These Pulldown menu panes must have been created as children of the MenuBar. The user interacts with the MenuBar by using either the mouse or the keyboard.</p>
<p>The MenuBar displays a 3-D shadow along its border. The application controls the shadow attributes using the visual-related resources supported by <b>XmManager</b>.</p>
<p>The MenuBar widget is homogeneous in that it accepts only children that are a subclass of <b>XmCascadeButton</b> or <b>XmCascadeButtonGadget</b>. Attempting to insert a child of a different class results in a warning message.</p>
<p>If the MenuBar does not have enough room to fit all of its subwidgets on a single line, the MenuBar attempts to wrap the remaining entries onto additional lines if allowed by the geometry manager of the parent widget.</p>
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
<p>For a complete definition of RowColumn and its associated resources, see <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the RowColumn widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmcascadebutton/">XmCascadeButton</a></b>(3), <b><a href="/docs/linux/man/3-xmcascadebuttongadget/">XmCascadeButtonGadget</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatepulldownmenu/">XmCreatePulldownMenu</a></b>(3), <b><a href="/docs/linux/man/3-xmcreatesimplemenubar/">XmCreateSimpleMenuBar</a></b>(3), <b><a href="/docs/linux/man/3-xmmanager/">XmManager</a></b>(3), <b><a href="/docs/linux/man/3-xmrowcolumn/">XmRowColumn</a></b>(3), and <b><a href="/docs/linux/man/3-xmvacreatesimplemenubar/">XmVaCreateSimpleMenuBar</a></b>(3).</p>

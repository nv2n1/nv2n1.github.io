---
title: "xtunrealizewidget(3)"
name: "xtunrealizewidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtunrealizewidget/"
description: "XtRealizeWidget, XtIsRealized, XtUnrealizeWidget – realize and unrealize widgets"
---

<p>XtRealizeWidget, XtIsRealized, XtUnrealizeWidget – realize and unrealize widgets</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtRealizeWidget(Widget <i>w</i>);</p>
<p>Boolean XtIsRealized(Widget <i>w</i>);</p>
<p>void XtUnrealizeWidget(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the widget is already realized, <b>XtRealizeWidget</b> simply returns. Otherwise, it performs the following:</p>
<ul> <li>Binds all action names in the widget's translation table to procedures (see Section 10.1.2).</li> <li>Makes a post-order traversal of the widget tree rooted at the specified widget and calls the change_managed procedure of each composite widget that has one or more managed children.</li> <li>Constructs an <b>XSetWindowAttributes</b> structure filled in with information derived from the <b>Core</b> widget fields and calls the realize procedure for the widget, which adds any widget-specific attributes and creates the X window.</li> <li>If the widget is not a subclass of <b>compositeWidgetClass</b>, <b>XtRealizeWidget</b> returns; otherwise, it continues and performs the following:</li>
</ul> <ul> <li>Descends recursively to each of the widget's managed children and calls the realize procedures. Primitive widgets that instantiate children are responsible for realizing those children themselves.</li> <li>Maps all of the managed children windows that have mapped_when_managed <b>True</b>. (If a widget is managed but mapped_when_managed is <b>False</b>, the widget is allocated visual space but is not displayed. Some people seem to like this to indicate certain states.)</li>
</ul> <p>If the widget is a top-level shell widget (that is, it has no parent), and mapped_when_managed is <b>True</b>, <b>XtRealizeWidget</b> maps the widget window.</p>
<p>The <b>XtIsRealized</b> function returns <b>True</b> if the widget has been realized, that is, if the widget has a nonzero X window ID.</p>
<p>Some widget procedures (for example, set_values) might wish to operate differently after the widget has been realized.</p>
<p>The <b>XtUnrealizeWidget</b> function destroys the windows of an existing widget and all of its children (recursively down the widget tree). To recreate the windows at a later time, call <b>XtRealizeWidget</b> again. If the widget was managed, it will be unmanaged automatically before its window is freed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtmanagechildren/">XtManageChildren</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

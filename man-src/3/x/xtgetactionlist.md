---
title: "xtgetactionlist(3)"
name: "xtgetactionlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgetactionlist/"
description: "XtGetActionList – obtain class action list"
---

<p>XtGetActionList – obtain class action list</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetActionList(WidgetClass <i>widget_class</i>, XtActionList* <i>actions_return</i>, Cardinal* <i>num_actions_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>widget_class</i></dt> 
<dd>Specifies the widget class whose actions are to be returned.</dd> 
<dt><i>actions_return</i></dt> 
<dd>Returns the action list.</dd> 
<dt><i>num_actions_return</i></dt> 
<dd>Returns the number of action procedures declared by the class.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtGetActionList</b> returns the action table defined by the specified widget class. This table does not include actions defined by the superclasses. If <i>widget_class</i> is not initialized, or is not <b>coreWidgetClass</b> or a subclass thereof, or if the class does not define any actions, *<i>actions_return</i> will be NULL and *<i>num_actions_return</i> will be zero. If *<i>actions_return</i> is non-NULL the client is responsible for freeing the table using <b>XtFree</b> when it is no longer needed.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

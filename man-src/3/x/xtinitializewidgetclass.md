---
title: "xtinitializewidgetclass(3)"
name: "xtinitializewidgetclass"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtinitializewidgetclass/"
description: "XtInitializeWidgetClass – initialize a widget class"
---

<p>XtInitializeWidgetClass – initialize a widget class</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtInitializeWidgetClass(WidgetClass <i>object_class</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>object_class</i></dt> 
<dd>Specifies the object class to initialize.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the specified widget class is already initialized, <b>XtInitializeWidgetClass</b> returns immediately.</p>
<p>If the class initialization procedure registers type converters, these type converters are not available until the first object of the class or subclass is created or <b>XtInitializeWidgetClass</b> is called.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

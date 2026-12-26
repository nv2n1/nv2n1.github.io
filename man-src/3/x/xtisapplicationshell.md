---
title: "xtisapplicationshell(3)"
name: "xtisapplicationshell"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtisapplicationshell/"
description: "XtClass, XtSuperclass, XtIsSubclass, XtCheckSubclass, XtIsObject, XtIsRectObj, XtIsWidget, XtIsComposite, XtIsConstraint, XtIsShell, XtIsOverrideShell, XtIsWMShell, XtIsVendorShell, XtIsTransientShell, XtIsTopLevelShell, XtIsApplicationShell, XtIsSessionShell – obtain and verify a widget's class"
---

<p>XtClass, XtSuperclass, XtIsSubclass, XtCheckSubclass, XtIsObject, XtIsRectObj, XtIsWidget, XtIsComposite, XtIsConstraint, XtIsShell, XtIsOverrideShell, XtIsWMShell, XtIsVendorShell, XtIsTransientShell, XtIsTopLevelShell, XtIsApplicationShell, XtIsSessionShell - obtain and verify a widget's class</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>WidgetClass XtClass(Widget <i>w</i>);</p>
<p>WidgetClass XtSuperclass(Widget <i>w</i>);</p>
<p>Boolean XtIsSubclass(Widget <i>w</i>, WidgetClass <i>widget_class</i>);</p>
<p>void XtCheckSubclass(Widget <i>widget</i>, WidgetClass <i>widget_class</i>, String <i>message</i>);</p>
<p>Boolean XtIsObject(Widget <i>w</i>);</p>
<p>Boolean XtIsRectObj(Widget <i>w</i>);</p>
<p>Boolean XtIsWidget(Widget <i>w</i>);</p>
<p>Boolean XtIsComposite(Widget <i>w</i>);</p>
<p>Boolean XtIsConstraint(Widget <i>w</i>);</p>
<p>Boolean XtIsShell(Widget <i>w</i>);</p>
<p>Boolean XtIsOverrideShell(Widget <i>w</i>);</p>
<p>Boolean XtIsWMShell(Widget <i>w</i>);</p>
<p>Boolean XtIsVendorShell(Widget <i>w</i>);</p>
<p>Boolean XtIsTransientShell(Widget <i>w</i>);</p>
<p>Boolean XtIsTopLevelShell(Widget <i>w</i>);</p>
<p>Boolean XtIsApplicationShell(Widget <i>w</i>);</p>
<p>Boolean XtIsSessionShell(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd> 
<dt><i>widget_class</i></dt> 
<dd>Specifies the widget class.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies the message that is to be used.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtClass</b> function returns a pointer to the widget's class structure.</p>
<p>The <b>XtSuperclass</b> function returns a pointer to the widget's superclass class structure.</p>
<p>The <b>XtIsSubclass</b> function returns <b>True</b> if the class of the specified widget is equal to or is a subclass of the specified class. The widget's class can be any number of subclasses down the chain and need not be an immediate subclass of the specified class. Composite widgets that need to restrict the class of the items they contain can use <b>XtIsSubclass</b> to find out if a widget belongs to the desired class of objects.</p>
<p>The <b>XtCheckSubclass</b> macro determines if the class of the specified widget is equal to or is a subclass of the specified widget class. The widget can be any number of subclasses down the chain and need not be an immediate subclass of the specified widget class. If the specified widget is not a subclass, <b>XtCheckSubclass</b> constructs an error message from the supplied message, the widget's actual class, and the expected class and calls <b>XtErrorMsg</b>. <b>XtCheckSubclass</b> should be used at the entry point of exported routines to ensure that the client has passed in a valid widget class for the exported operation.</p>
<p><b>XtCheckSubclass</b> is only executed when the widget has been compiled with the compiler symbol DEBUG defined; otherwise, it is defined as the empty string and generates no code.</p>
<p>To test if a given widget belongs to a subclass of an Intrinsics-defined class, the Intrinsics defines macros or functions equivalent to <b>XtIsSubclass</b> for each of the built-in classes. These procedures are <b>XtIsObject</b>, <b>XtIsRectObj</b>, <b>XtIsWidget</b>, <b>XtIsComposite</b>, <b>XtIsConstraint</b>, <b>XtIsShell</b>, <b>XtIsOverrideShell</b>, <b>XtIsWMShell</b>, <b>XtIsVendorShell</b>, <b>XtIsTransientShell</b>, <b>XtIsTopLevelShell</b>, <b>XtIsApplicationShell</b>, and <b>XtIsSessionShell</b>.</p>
<p>The</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtapperrormsg/">XtAppErrorMsg</a>(3), <a href="/docs/linux/man/3-xtdisplay/">XtDisplay</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

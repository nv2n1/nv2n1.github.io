---
title: "xtvaappcreateshell(3)"
name: "xtvaappcreateshell"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtvaappcreateshell/"
description: "XtAppCreateShell, XtVaAppCreateShell – create top-level widget instance"
---

<p>XtAppCreateShell, XtVaAppCreateShell – create top-level widget instance</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Widget XtAppCreateShell(const char *<i>application_name</i>, const char *<i>application_class</i>, WidgetClass <i>widget_class</i>, Display *<i>display</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>Widget XtVaAppCreateShell(const char * <i>application_name</i>, const char * <i>application_class</i>, WidgetClass <i>widget_class</i>, Display *<i>display</i>, ...);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>application_name</i></dt> 
<dd>Specifies the name of the application instance.</dd> 
<dt><i>application_class</i></dt> 
<dd>Specifies the class name of this application, which usually is the generic name for all instances of this application.</dd> 
<dt><i>widget_class</i></dt> 
<dd>Specifies the widget class that the application top-level widget should be.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the display from which to get the resources.</dd> 
<dt><i>args</i></dt> 
<dd>Specifies the argument list from which to get the resources.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of arguments in the argument list.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable argument list from which to get the resources.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppCreateShell</b> function saves the specified application name and application class for qualifying all widget resource specifiers. The application name and application class are used as the left-most components in all widget resource names for this application. <b>XtAppCreateShell</b> should be used to create a new logical application within a program or to create a shell on another display. In the first case, it allows the specification of a new root in the resource hierarchy. In the second case, it uses the resource database associated with the other display.</p>
<p>Note that the widget returned by <b>XtAppCreateShell</b> has the WM_COMMAND property set for session managers (see Chapter 4).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtcreatewidget/">XtCreateWidget</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

---
title: "xtcreateapplicationshell(3)"
name: "xtcreateapplicationshell"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtcreateapplicationshell/"
description: "XtCreateApplicationShell – create top-level widget instance"
---

<p>XtCreateApplicationShell – create top-level widget instance</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Widget XtCreateApplicationShell(const char *<i>name</i>, WidgetClass <i>widget_class</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the shell.</dd> 
<dt><i>args</i></dt> 
<dd>Specifies the argument list to override any other resource specifications.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of arguments in the argument list.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The procedure <b>XtCreateApplicationShell</b> calls <b>XtAppCreateShell</b> with the <i>application</i> NULL, the application class passed to <b>XtInitialize</b>, and the default application context created by <b>XtInitialize</b>. This routine has been replaced by <b>XtAppCreateShell</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappcreateshell/">XtAppCreateShell</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

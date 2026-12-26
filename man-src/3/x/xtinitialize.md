---
title: "xtinitialize(3)"
name: "xtinitialize"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtinitialize/"
description: "XtInitialize – initialize"
---

<p>XtInitialize – initialize</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Widget XtInitialize(const char *<i>shell_name</i>, const char *<i>application_class</i>, XrmOptionDescRec* <i>options</i>, Cardinal <i>num_options</i>, int* <i>argc</i>, char** <i>argv</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>shell_name</i></dt> 
<dd>Specifies the name of the created shell widget.</dd> 
<dt><i>application_class</i></dt> 
<dd>Specifies the class name of this application, which usually is the generic name for all instances of this application.</dd> 
<dt><i>options</i></dt> 
<dd>Specifies how to parse the command line for any application-specific resources. The options argument is passed as a parameter to <b>XrmParseCommand</b>. For further information, see <i>Xlib - C Language X Interface</i>.</dd> 
<dt><i>num_options</i></dt> 
<dd>Specifies the number of entries in the options list.</dd> 
<dt><i>argc</i></dt> 
<dd>Specifies a pointer to the number of command line parameters.</dd> 
<dt><i>argv</i></dt> 
<dd>Specifies the command line parameters.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtInitialize</b> calls <b>XtToolkitInitialize</b> followed by <b>XtOpenDisplay</b> with <i>display_string</i> NULL and <i>application_name</i> NULL, and finally calls <b>XtAppCreateShell</b> with <i>application_name</i> NULL, <i>widget_class</i> <b>applicationShellWidgetClass</b>, and the specified <i>args</i> and <i>num_args</i> and returns the created shell. The semantics of calling <b>XtInitialize</b> more than once are undefined. This routine has been replaced by <b>XtAppInitialize</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xtappinitialize/">XtAppInitialize</a></b>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

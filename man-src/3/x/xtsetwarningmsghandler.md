---
title: "xtsetwarningmsghandler(3)"
name: "xtsetwarningmsghandler"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetwarningmsghandler/"
description: "XtErrorMsg, XtSetErrorMsgHandler, XtWarningMsg, XtSetWarningMsgHandler – high-level error handlers"
---

<p>XtErrorMsg, XtSetErrorMsgHandler, XtWarningMsg, XtSetWarningMsgHandler – high-level error handlers</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtErrorMsg(const char *<i>name</i>, const char *<i>type</i>, const char *<i>class</i>, const char *<i>defaultMsg</i>, String *<i>params</i>, Cardinal *<i>num_params</i>);</p>
<p>void XtSetErrorMsgHandler(XtErrorMsgHandler <i>msg_handler</i>);</p>
<p>void XtSetWarningMsgHandler(XtErrorMsgHandler <i>msg_handler</i>);</p>
<p>void XtWarningMsg(const char *<i>name</i>, const char *<i>type</i>, const char *<i>class</i>, const char *<i>defaultMsg</i>, String *<i>params</i>, Cardinal *<i>num_params</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>class</i></dt> 
<dd>Specifies the resource class of the error message.</dd> 
<dt><i>default</i></dt> 
<dd>Specifies the default message to use.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the general kind of error.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the detailed name of the error.</dd> 
<dt><i>msg_handler</i></dt> 
<dd>Specifies the new fatal error procedure, which should not return or the nonfatal error procedure, which usually returns.</dd> 
<dt><i>num_params</i></dt> 
<dd>Specifies the number of values in the parameter list.</dd> 
<dt><i>params</i></dt> 
<dd>Specifies a pointer to a list of values to be stored in the message.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtErrorMsg</b> function has been superceded by <b>XtAppErrorMsg</b>.</p>
<p>The <b>XtSetErrorMsgHandler</b> function has been superceded by <b>XtAppSetErrorMsgHandler</b>.</p>
<p>The <b>XtSetWarningMsgHandler</b> function has been superceded by <b>XtAppSetWarningMsgHandler</b>.</p>
<p>The <b>XtWarningMsg</b> function has been superceded by <b>XtAppWarningMsg</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xtapperrormsg/">XtAppErrorMsg</a></b>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

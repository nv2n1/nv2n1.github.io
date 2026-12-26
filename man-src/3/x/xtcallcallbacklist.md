---
title: "xtcallcallbacklist(3)"
name: "xtcallcallbacklist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtcallcallbacklist/"
description: "XtCallCallbacks, XtCallCallbackList, XtHasCallbacks – process callbacks"
---

<p>XtCallCallbacks, XtCallCallbackList, XtHasCallbacks – process callbacks</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtCallCallbacks(Widget <i>w</i>, const char *<i>callback_name</i>, XtPointer <i>call_data</i>);</p>
<p>void XtCallCallbackList(Widget <i>w</i>, XtCallbackList <i>callbacks</i>, XtPointer <i>call_data</i>);</p>
<p>typedef enum {XtCallbackNoList, XtCallbackHasNone, XtCallbackHasSome} XtCallbackStatus;</p>
<p>XtCallbackStatus XtHasCallbacks(Widget <i>w</i>, const char *<i>callback_name</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>callback_name</i></dt> 
<dd>Specifies the callback list to be executed or checked.</dd> 
<dt><i>call_data</i></dt> 
<dd>Specifies a callback-list specific data value to pass to each of the callback procedure in the list.</dd> 
<dt><i>callbacks</i></dt> 
<dd>Specifies the callback list to be executed.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtCallCallbacks</b> function calls each procedure that is registered in the specified widget's callback list.</p>
<p>If <i>callbacks</i> is not NULL, <b>XtCallCallbackList</b> calls each of the callback procedures in the list, passing client data and <i>call_data</i>. The <i>callbacks</i> parameter must specify the contents of a widget or object resource declared with representation type <b>XtRCallback</b>.</p>
<p>The <b>XtHasCallbacks</b> function first checks to see if the widget has a callback list identified by callback_name. If the callback list does not exist, <b>XtHasCallbacks</b> returns <b>XtCallbackNoList</b>. If the callback list exists but is empty, it returns <b>XtCallbackHasNone</b>. If the callback list exists and has at least one callback registered, it returns <b>XtCallbackHasSome</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtaddcallback/">XtAddCallback</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

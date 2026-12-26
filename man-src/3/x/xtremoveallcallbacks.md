---
title: "xtremoveallcallbacks(3)"
name: "xtremoveallcallbacks"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtremoveallcallbacks/"
description: "XtAddCallback, XtAddCallbacks, XtRemoveCallback, XtRemoveCallbacks, XtRemoveAllCallbacks – add and remove callback procedures"
---

<p>XtAddCallback, XtAddCallbacks, XtRemoveCallback, XtRemoveCallbacks, XtRemoveAllCallbacks – add and remove callback procedures</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAddCallback(Widget <i>w</i>, const char *<i>callback_name</i>, XtCallbackProc <i>callback</i>, XtPointer <i>client_data</i>);</p>
<p>void XtAddCallbacks(Widget <i>w</i>, const char *<i>callback_name</i>, XtCallbackList <i>callbacks</i>);</p>
<p>void XtRemoveCallback(Widget <i>w</i>, const char *<i>callback_name</i>, XtCallbackProc <i>callback</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveCallbacks(Widget <i>w</i>, const char *<i>callback_name</i>, XtCallbackList <i>callbacks</i>);</p>
<p>void XtRemoveAllCallbacks(Widget <i>w</i>, const char *<i>callback_name</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>Specifies the callback procedure.</dd> 
<dt><i>callbacks</i></dt> 
<dd>Specifies the null-terminated list of callback procedures and corresponding client data.</dd> 
<dt><i>callback_name</i></dt> 
<dd>Specifies the callback list to which the procedure is to be appended or deleted.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the argument that is to be passed to the specified procedure when it is invoked by XtCallbacks or NULL, or the client data to match on the registered callback procedures.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAddCallback</b> function adds the specified callback procedure to the specified widget's callback list.</p>
<p>The <b>XtAddCallbacks</b> add the specified list of callbacks to the specified widget's callback list.</p>
<p>The <b>XtRemoveCallback</b> function removes a callback only if both the procedure and the client data match.</p>
<p>The <b>XtRemoveCallbacks</b> function removes the specified callback procedures from the specified widget's callback list.</p>
<p>The <b>XtRemoveAllCallbacks</b> function removes all the callback procedures from the specified widget's callback list.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtcallcallbacks/">XtCallCallbacks</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

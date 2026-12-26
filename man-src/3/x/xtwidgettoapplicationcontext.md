---
title: "xtwidgettoapplicationcontext(3)"
name: "xtwidgettoapplicationcontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtwidgettoapplicationcontext/"
description: "XtCreateApplicationContext, XtDestroyApplicationContext, XtWidgetToApplicationContext, XtToolkitInitialize – create, destroy, and obtain an application context"
---

<p>XtCreateApplicationContext, XtDestroyApplicationContext, XtWidgetToApplicationContext, XtToolkitInitialize – create, destroy, and obtain an application context</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtAppContext XtCreateApplicationContext(void);</p>
<p>void XtDestroyApplicationContext(XtAppContext <i>app_context</i>);</p>
<p>XtAppContext XtWidgetToApplicationContext(Widget <i>w</i>);</p>
<p>void XtToolkitInitialize(void);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget that you want the application context for.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtCreateApplicationContext</b> function returns an application context, which is an opaque type. Every application must have at least one application context.</p>
<p>The <b>XtDestroyApplicationContext</b> function destroys the specified application context as soon as it is safe to do so. If called from with an event dispatch (for example, a callback procedure), <b>XtDestroyApplicationContext</b> does not destroy the application context until the dispatch is complete.</p>
<p>The <b>XtWidgetToApplicationContext</b> function returns the application context for the specified widget.</p>
<p>The <b>XtToolkitInitialize</b> function initializes the Intrinsics internals. If <b>XtToolkitInitialize</b> was previously called it returns immediately.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtdisplayinitialize/">XtDisplayInitialize</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

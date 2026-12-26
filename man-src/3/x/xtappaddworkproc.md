---
title: "xtappaddworkproc(3)"
name: "xtappaddworkproc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappaddworkproc/"
description: "XtAppAddWorkProc, XtRemoveWorkProc – Add and remove background processing procedures"
---

<p>XtAppAddWorkProc, XtRemoveWorkProc – Add and remove background processing procedures</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtWorkProcId XtAppAddWorkProc(XtAppContext <i>app_context</i>, XtWorkProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveWorkProc(XtWorkProcId <i>id</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context that identifies the application.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the argument that is to be passed to the specified procedure when it is called.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to be called.</dd> 
<dt><i>id</i></dt> 
<dd>Specifies which work procedure to remove.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtAppAddWorkProc</b> function adds the specified work procedure for the application identified by app_context.</p>
<p>The <b>XtRemoveWorkProc</b> function explicitly removes the specified background work procedure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappnextevent/">XtAppNextEvent</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

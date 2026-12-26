---
title: "xtsessionreturntoken(3)"
name: "xtsessionreturntoken"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsessionreturntoken/"
description: "XtSessionGetToken, XtSessionReturnToken – token management for checkpointing"
---

<p>XtSessionGetToken, XtSessionReturnToken – token management for checkpointing</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtCheckpointToken XtSessionGetToken(Widget <i>w</i>);</p>
<p>void XtSessionReturnToken(XtCheckpointToken <i>token</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>w</i></dt> 
<dd>Specifies the session widget.</dd> 
<dt><i>token</i></dt> 
<dd>Specifies the token to be returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtSessionGetToken</b> function will return NULL if the checkpoint operation instigated by the session manager is not currently under way.</p>
<p>To indicate the completion of a deferred save operation and to return the checkpoint token use <b>XtSessionReturnToken</b>.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

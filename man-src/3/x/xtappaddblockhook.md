---
title: "xtappaddblockhook(3)"
name: "xtappaddblockhook"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappaddblockhook/"
description: "XtAppAddBlockHook, XtRemoveBlockHook – register a block hook procedure"
---

<p>XtAppAddBlockHook, XtRemoveBlockHook – register a block hook procedure</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtBlockHookId XtAppAddBlockHook(XtAppContext <i>app_context</i>, XtBlockHookProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveBlockHook(XtBlockHookId <i>id</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the block hook procedure.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the application-specific data to be passed to the block hook.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtAppAddBlockHook</b> registers the specified procedure and returns an identifier for it. The hook is called at any time in the future when the Intrinsics are about to block pending some input.</p>
<p>Block hook procedures are removed automatically and the <b>XtBlockHookId</b> is destroyed when the application context in which they were added is destroyed.</p>
<p><b>XtRemoveBlockHook</b> removes the specified block hook procedure from the list in which it was registered.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

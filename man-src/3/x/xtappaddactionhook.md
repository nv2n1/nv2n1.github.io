---
title: "xtappaddactionhook(3)"
name: "xtappaddactionhook"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappaddactionhook/"
description: "XtAppAddActionHook, XtRemoveActionHook – register an action hook procedure"
---

<p>XtAppAddActionHook, XtRemoveActionHook – register an action hook procedure</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtActionHookId XtAppAddActionHook(XtAppContext <i>app_context</i>, XtActionHookProc <i>proc</i>, XtPointer <i>client_data</i>);</p>
<p>void XtRemoveActionHook(XtActionHookId <i>id</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the action hook procedure.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the application-specific data to be passed to the action hook.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtAppAddActionHook</b> adds the specified procedure to the front of a list maintained in the application context. In the future, when an action routine is about to be invoked for any widget in this application context, either through the translation manager or via <b>XtCallActionProc</b>, the action hohok procedures will be called in reverse order of registration jut prior to invoking the action routine.</p>
<p>Action hook procedures are removed automatically and the <b>XtActionHookId</b> s destroyed when the application context in which they were added is destroyed.</p>
<p><b>XtRemoveActionHook</b> removes the specified action hook procedure from the list in which it was registered.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

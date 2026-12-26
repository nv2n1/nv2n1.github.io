---
title: "xtregistergrabaction(3)"
name: "xtregistergrabaction"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtregistergrabaction/"
description: "XtRegisterGrabAction – register button and key grabs"
---

<p>XtRegisterGrabAction – register button and key grabs</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtRegisterGrabAction(XtActionProc <i>action_proc</i>, Boolean <i>owner_events</i>, unsigned int <i>event_mask</i>, int <i>pointer_mode</i>, int <i>keyboard_mode</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>action_proc</i></dt> 
<dd>Specifies the action procedure to search for in translation tables.</dd> 
<dt><i>action</i></dt> 
 
<dt><i>event</i></dt> 
 
<dt><i>params</i></dt> 
 
<dt><i>num_params</i></dt> 
<dd>Specify arguments to <b>XtGrabButton</b> or <b>XtGrabKey</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtRegisterGrabAction</b> adds the specified <i>action_proc</i> to a list known to the translation manager.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>

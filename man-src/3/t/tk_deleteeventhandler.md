---
title: "tk_deleteeventhandler(3)"
name: "tk_deleteeventhandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_deleteeventhandler/"
description: "Tk_CreateEventHandler, Tk_DeleteEventHandler – associate procedure callback with an X event"
---

<p>Tk_CreateEventHandler, Tk_DeleteEventHandler – associate procedure callback with an X event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_CreateEventHandler(tkwin, mask, proc, clientData)
Tk_DeleteEventHandler(tkwin, mask, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window in which events may occur.</dd> 
<dt>unsigned long <i>mask</i> (in)</dt> 
<dd>Bit-mask of events (such as <b>ButtonPressMask</b>) for which <i>proc</i> should be called.</dd> 
<dt>Tk_EventProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke whenever an event in <i>mask</i> occurs in the window given by <i>tkwin</i>.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_CreateEventHandler</b> arranges for <i>proc</i> to be invoked in the future whenever one of the event types specified by <i>mask</i> occurs in the window specified by <i>tkwin</i>. The callback to <i>proc</i> will be made by <b>Tk_HandleEvent</b>; this mechanism only works in programs that dispatch events through <b>Tk_HandleEvent</b> (or through other Tk procedures that call <b>Tk_HandleEvent</b>, such as <b>Tcl_DoOneEvent</b> or <b>Tk_MainLoop</b>).</p>
<p><i>Proc</i> should have arguments and result that match the type <b>Tk_EventProc</b>:</p> <pre>typedef void <b>Tk_EventProc</b>(
        ClientData <i>clientData</i>,
        XEvent *<i>eventPtr</i>);</pre><p>The <i>clientData</i> parameter to <i>proc</i> is a copy of the <i>clientData</i> argument given to <b>Tk_CreateEventHandler</b> when the callback was created. Typically, <i>clientData</i> points to a data structure containing application-specific information about the window in which the event occurred. <i>EventPtr</i> is a pointer to the X event, which will be one of the ones specified in the <i>mask</i> argument to <b>Tk_CreateEventHandler</b>.</p><p><b>Tk_DeleteEventHandler</b> may be called to delete a previously-created event handler: it deletes the first handler it finds that is associated with <i>tkwin</i> and matches the <i>mask</i>, <i>proc</i>, and <i>clientData</i> arguments. If no such handler exists, then <b>Tk_HandleEvent</b> returns without doing anything. Although Tk supports it, it's probably a bad idea to have more than one callback with the same <i>mask</i>, <i>proc</i>, and <i>clientData</i> arguments. When a window is deleted all of its handlers will be deleted automatically; in this case there is no need to call <b>Tk_DeleteEventHandler</b>.</p>
<p>If multiple handlers are declared for the same type of X event on the same window, then the handlers will be invoked in the order they were created.</p> <h2>KEYWORDS</h2>
<p>bind, callback, event, handler</p>

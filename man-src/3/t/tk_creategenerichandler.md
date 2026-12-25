---
title: "tk_creategenerichandler(3)"
name: "tk_creategenerichandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_creategenerichandler/"
description: "Tk_CreateGenericHandler, Tk_DeleteGenericHandler – associate procedure callback with all X events"
---

<p>Tk_CreateGenericHandler, Tk_DeleteGenericHandler – associate procedure callback with all X events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_CreateGenericHandler(proc, clientData)
Tk_DeleteGenericHandler(proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_GenericProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke whenever any X event occurs on any display.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_CreateGenericHandler</b> arranges for <i>proc</i> to be invoked in the future whenever any X event occurs. This mechanism is <i>not</i> intended for dispatching X events on windows managed by Tk (you should use <b>Tk_CreateEventHandler</b> for this purpose). <b>Tk_CreateGenericHandler</b> is intended for other purposes, such as tracing X events, monitoring events on windows not owned by Tk, accessing X-related libraries that were not originally designed for use with Tk, and so on.</p>
<p>The callback to <i>proc</i> will be made by <b>Tk_HandleEvent</b>; this mechanism only works in programs that dispatch events through <b>Tk_HandleEvent</b> (or through other Tk procedures that call <b>Tk_HandleEvent</b>, such as <b>Tcl_DoOneEvent</b> or <b>Tk_MainLoop</b>).</p>
<p><i>Proc</i> should have arguments and result that match the type <b>Tk_GenericProc</b>:</p> <pre>typedef int <b>Tk_GenericProc</b>(
        ClientData <i>clientData</i>,
        XEvent *<i>eventPtr</i>);</pre><p>The <i>clientData</i> parameter to <i>proc</i> is a copy of the <i>clientData</i> argument given to <b>Tk_CreateGenericHandler</b> when the callback was created. Typically, <i>clientData</i> points to a data structure containing application-specific information about how to handle events. <i>EventPtr</i> is a pointer to the X event.</p><p>Whenever an X event is processed by <b>Tk_HandleEvent</b>, <i>proc</i> is called. The return value from <i>proc</i> is normally 0. A non-zero return value indicates that the event is not to be handled further; that is, <i>proc</i> has done all processing that is to be allowed for the event.</p>
<p>If there are multiple generic event handlers, each one is called for each event, in the order in which they were established.</p>
<p><b>Tk_DeleteGenericHandler</b> may be called to delete a previously-created generic event handler: it deletes each handler it finds that matches the <i>proc</i> and <i>clientData</i> arguments. If no such handler exists, then <b>Tk_DeleteGenericHandler</b> returns without doing anything. Although Tk supports it, it's probably a bad idea to have more than one callback with the same <i>proc</i> and <i>clientData</i> arguments.</p>
<p>Establishing a generic event handler does nothing to ensure that the process will actually receive the X events that the handler wants to process. For example, it is the caller's responsibility to invoke <b>XSelectInput</b> to select the desired events, if that is necessary.</p> <h2>KEYWORDS</h2>
<p>bind, callback, event, handler</p>

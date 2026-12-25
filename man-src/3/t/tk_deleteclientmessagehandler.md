---
title: "tk_deleteclientmessagehandler(3)"
name: "tk_deleteclientmessagehandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_deleteclientmessagehandler/"
description: "Tk_CreateClientMessageHandler, Tk_DeleteClientMessageHandler – associate procedure callback with ClientMessage type X events"
---

<p>Tk_CreateClientMessageHandler, Tk_DeleteClientMessageHandler – associate procedure callback with ClientMessage type X events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_CreateClientMessageHandler(proc)
Tk_DeleteClientMessageHandler(proc)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_ClientMessageProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke whenever a ClientMessage X event occurs on any display.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_CreateClientMessageHandler</b> arranges for <i>proc</i> to be invoked in the future whenever a ClientMessage X event occurs that is not handled by <b>WM_PROTOCOL</b>. <b>Tk_CreateClientMessageHandler</b> is intended for use by applications which need to watch X ClientMessage events, such as drag and drop applications.</p>
<p>The callback to <i>proc</i> will be made by <b>Tk_HandleEvent</b>; this mechanism only works in programs that dispatch events through <b>Tk_HandleEvent</b> (or through other Tk procedures that call <b>Tk_HandleEvent</b>, such as <b>Tcl_DoOneEvent</b> or <b>Tk_MainLoop</b>).</p>
<p><i>Proc</i> should have arguments and result that match the type <b>Tk_ClientMessageProc</b>:</p> <pre>typedef int <b>Tk_ClientMessageProc</b>(
        Tk_Window <i>tkwin</i>,
        XEvent *<i>eventPtr</i>);</pre><p>The <i>tkwin</i> parameter to <i>proc</i> is the Tk window which is associated with this event. <i>EventPtr</i> is a pointer to the X event.</p><p>Whenever an X ClientMessage event is processed by <b>Tk_HandleEvent</b>, the <i>proc</i> is called if it was not handled as a <b>WM_PROTOCOL</b>. The return value from <i>proc</i> is normally 0. A non-zero return value indicates that the event is not to be handled further; that is, <i>proc</i> has done all processing that is to be allowed for the event.</p>
<p>If there are multiple ClientMessage event handlers, each one is called for each event, in the order in which they were established.</p>
<p><b>Tk_DeleteClientMessageHandler</b> may be called to delete a previously-created ClientMessage event handler: it deletes each handler it finds that matches the <i>proc</i> argument. If no such handler exists, then <b>Tk_DeleteClientMessageHandler</b> returns without doing anything. Although Tk supports it, it's probably a bad idea to have more than one callback with the same <i>proc</i> argument.</p> <h2>KEYWORDS</h2>
<p>bind, callback, event, handler</p>

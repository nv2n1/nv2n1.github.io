---
title: "tcl_createchannelhandler(3)"
name: "tcl_createchannelhandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_createchannelhandler/"
description: "Tcl_CreateChannelHandler, Tcl_DeleteChannelHandler – call a procedure when a channel becomes readable or writable"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CreateChannelHandler, Tcl_DeleteChannelHandler - call a procedure when a channel becomes readable or writable</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_CreateChannelHandler(channel, mask, proc, clientData)
void
Tcl_DeleteChannelHandler(channel, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Channel <i>channel</i> (in)</dt> 
<dd>Tcl channel such as returned by <b>Tcl_CreateChannel</b>.</dd> 
<dt>int <i>mask</i> (in)</dt> 
<dd>Conditions under which <i>proc</i> should be called: OR-ed combination of <b>TCL_READABLE</b>, <b>TCL_WRITABLE</b> and <b>TCL_EXCEPTION</b>. Specify a zero value to temporarily disable an existing handler.</dd> 
<dt>Tcl_FileProc <i>*proc</i> (in)</dt> 
<dd>Procedure to invoke whenever the channel indicated by <i>channel</i> meets the conditions specified by <i>mask</i>.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CreateChannelHandler</b> arranges for <i>proc</i> to be called in the future whenever input or output becomes possible on the channel identified by <i>channel</i>, or whenever an exceptional condition exists for <i>channel</i>. The conditions of interest under which <i>proc</i> will be invoked are specified by the <i>mask</i> argument. See the manual entry for <b>fileevent</b> for a precise description of what it means for a channel to be readable or writable. <i>Proc</i> must conform to the following prototype:</p>
 <pre>typedef void <b>Tcl_ChannelProc</b>(
        ClientData <i>clientData</i>,
        int <i>mask</i>);</pre> <p>The <i>clientData</i> argument is the same as the value passed to <b>Tcl_CreateChannelHandler</b> when the handler was created. Typically, <i>clientData</i> points to a data structure containing application-specific information about the channel. <i>Mask</i> is an integer mask indicating which of the requested conditions actually exists for the channel; it will contain a subset of the bits from the <i>mask</i> argument to <b>Tcl_CreateChannelHandler</b> when the handler was created.</p>
<p>Each channel handler is identified by a unique combination of <i>channel</i>, <i>proc</i> and <i>clientData</i>. There may be many handlers for a given channel as long as they do not have the same <i>channel</i>, <i>proc</i>, and <i>clientData</i>. If <b>Tcl_CreateChannelHandler</b> is invoked when there is already a handler for <i>channel</i>, <i>proc</i>, and <i>clientData</i>, then no new handler is created; instead, the <i>mask</i> is changed for the existing handler.</p>
<p><b>Tcl_DeleteChannelHandler</b> deletes a channel handler identified by <i>channel</i>, <i>proc</i> and <i>clientData</i>; if no such handler exists, the call has no effect.</p>
<p>Channel handlers are invoked via the Tcl event mechanism, so they are only useful in applications that are event-driven. Note also that the conditions specified in the <i>mask</i> argument to <i>proc</i> may no longer exist when <i>proc</i> is invoked: for example, if there are two handlers for <b>TCL_READABLE</b> on the same channel, the first handler could consume all of the available input so that the channel is no longer readable when the second handler is invoked. For this reason it may be useful to use nonblocking I/O on channels for which there are event handlers.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-notifier/">Notifier</a>(3tcl), <a href="/docs/linux/man/3-tcl_createchannel/">Tcl_CreateChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_openfilechannel/">Tcl_OpenFileChannel</a>(3tcl), vwait(3tcl)</p> <h2>KEYWORDS</h2>
<p>blocking, callback, channel, events, handler, nonblocking</p>

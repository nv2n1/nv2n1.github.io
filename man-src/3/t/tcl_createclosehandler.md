---
title: "tcl_createclosehandler(3)"
name: "tcl_createclosehandler"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_createclosehandler/"
description: "Tcl_CreateCloseHandler, Tcl_DeleteCloseHandler – arrange for callbacks when channels are closed"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_CreateCloseHandler, Tcl_DeleteCloseHandler - arrange for callbacks when channels are closed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_CreateCloseHandler(channel, proc, clientData)
void
Tcl_DeleteCloseHandler(channel, proc, clientData)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Channel <i>channel</i> (in)</dt> 
<dd>The channel for which to create or delete a close callback.</dd> 
<dt>Tcl_CloseProc <i>*proc</i> (in)</dt> 
<dd>The procedure to call as the callback.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to <i>proc</i>. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_CreateCloseHandler</b> arranges for <i>proc</i> to be called when <i>channel</i> is closed with <b>Tcl_Close</b> or <b>Tcl_UnregisterChannel</b>, or using the Tcl <b>close</b> command. <i>Proc</i> should match the following prototype:</p>
 <pre>typedef void <b>Tcl_CloseProc</b>(
        ClientData <i>clientData</i>);</pre> <p>The <i>clientData</i> is the same as the value provided in the call to <b>Tcl_CreateCloseHandler</b>.</p>
<p><b>Tcl_DeleteCloseHandler</b> removes a close callback for <i>channel</i>. The <i>proc</i> and <i>clientData</i> identify which close callback to remove; <b>Tcl_DeleteCloseHandler</b> does nothing if its <i>proc</i> and <i>clientData</i> arguments do not match the <i>proc</i> and <i>clientData</i> for a close handler for <i>channel</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-close/">close</a>(3tcl), <a href="/docs/linux/man/3-tcl_close/">Tcl_Close</a>(3tcl), <a href="/docs/linux/man/3-tcl_unregisterchannel/">Tcl_UnregisterChannel</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>callback, channel closing</p>

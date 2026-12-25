---
title: "tcl_getstackedchannel(3)"
name: "tcl_getstackedchannel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getstackedchannel/"
description: "Tcl_StackChannel, Tcl_UnstackChannel, Tcl_GetStackedChannel, Tcl_GetTopChannel – manipulate stacked I/O channels"
---

<p>Tcl_StackChannel, Tcl_UnstackChannel, Tcl_GetStackedChannel, Tcl_GetTopChannel – manipulate stacked I/O channels</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Channel
Tcl_StackChannel(interp, typePtr, clientData, mask, channel)
int
Tcl_UnstackChannel(interp, channel)
Tcl_Channel
Tcl_GetStackedChannel(channel)
Tcl_Channel
Tcl_GetTopChannel(channel)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Interpreter for error reporting.</dd> 
<dt>const Tcl_ChannelType <i>*typePtr</i> (in)</dt> 
<dd>The new channel I/O procedures to use for <i>channel</i>.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>Arbitrary one-word value to pass to channel I/O procedures.</dd> 
<dt>int <i>mask</i> (in)</dt> 
<dd>Conditions under which <i>channel</i> will be used: OR-ed combination of <b>TCL_READABLE</b>, <b>TCL_WRITABLE</b> and <b>TCL_EXCEPTION</b>. This can be a subset of the operations currently allowed on <i>channel</i>.</dd> 
<dt>Tcl_Channel <i>channel</i> (in)</dt> 
<dd>An existing Tcl channel such as returned by <b>Tcl_CreateChannel</b>.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>These functions are for use by extensions that add processing layers to Tcl I/O channels. Examples include compression and encryption modules. These functions transparently stack and unstack a new channel on top of an existing one. Any number of channels can be stacked together.</p>
<p>The implementation of the Tcl channel code was rewritten in 8.3.2 to correct some problems with the previous implementation with regard to stacked channels. Anyone using stacked channels or creating stacked channel drivers should update to the new <b>TCL_CHANNEL_VERSION_2</b> <b>Tcl_ChannelType</b> structure. See <b>Tcl_CreateChannel</b> for details.</p>
<p><b>Tcl_StackChannel</b> stacks a new <i>channel</i> on an existing channel with the same name that was registered for <i>channel</i> by <b>Tcl_RegisterChannel</b>.</p>
<p><b>Tcl_StackChannel</b> works by creating a new channel structure and placing itself on top of the channel stack. EOL translation, encoding and buffering options are shared between all channels in the stack. The hidden channel does no buffering, newline translations, or character set encoding. Instead, the buffering, newline translations, and encoding functions all remain at the top of the channel stack. A pointer to the new top channel structure is returned. If an error occurs when stacking the channel, NULL is returned instead.</p>
<p>The <i>mask</i> parameter specifies the operations that are allowed on the new channel. These can be a subset of the operations allowed on the original channel. For example, a read-write channel may become read-only after the <b>Tcl_StackChannel</b> call.</p>
<p>Closing a channel closes the channels stacked below it. The close of stacked channels is executed in a way that allows buffered data to be properly flushed.</p>
<p><b>Tcl_UnstackChannel</b> reverses the process. The old channel is associated with the channel name, and the processing module added by <b>Tcl_StackChannel</b> is destroyed. If there is no old channel, then <b>Tcl_UnstackChannel</b> is equivalent to <b>Tcl_Close</b>. If an error occurs unstacking the channel, <b>TCL_ERROR</b> is returned, otherwise <b>TCL_OK</b> is returned.</p>
<p><b>Tcl_GetTopChannel</b> returns the top channel in the stack of channels the supplied channel is part of.</p>
<p><b>Tcl_GetStackedChannel</b> returns the channel in the stack of channels which is just below the supplied channel.</p>
 <h2>SEE ALSO</h2>
<p>Notifier(3tcl), <a href="/docs/linux/man/3-tcl_createchannel/">Tcl_CreateChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_openfilechannel/">Tcl_OpenFileChannel</a>(3tcl), vwait(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>channel, compression</p>

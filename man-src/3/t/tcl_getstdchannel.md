---
title: "tcl_getstdchannel(3)"
name: "tcl_getstdchannel"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_getstdchannel/"
description: "Tcl_GetStdChannel, Tcl_SetStdChannel – procedures for retrieving and replacing the standard channels"
---

<p>Tcl_GetStdChannel, Tcl_SetStdChannel – procedures for retrieving and replacing the standard channels</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Channel
Tcl_GetStdChannel(type)
Tcl_SetStdChannel(channel, type)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>type</i> (in)</dt> 
<dd>The identifier for the standard channel to retrieve or modify. Must be one of <b>TCL_STDIN</b>, <b>TCL_STDOUT</b>, or <b>TCL_STDERR</b>.</dd> 
<dt>Tcl_Channel <i>channel</i> (in)</dt> 
<dd>The channel to use as the new value for the specified standard channel.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Tcl defines three special channels that are used by various I/O related commands if no other channels are specified. The standard input channel has a channel name of <b>stdin</b> and is used by <b>read</b> and <b>gets</b>. The standard output channel is named <b>stdout</b> and is used by <b>puts</b>. The standard error channel is named <b>stderr</b> and is used for reporting errors. In addition, the standard channels are inherited by any child processes created using <b>exec</b> or <b>open</b> in the absence of any other redirections.</p>
<p>The standard channels are actually aliases for other normal channels. The current channel associated with a standard channel can be retrieved by calling <b>Tcl_GetStdChannel</b> with one of <b>TCL_STDIN</b>, <b>TCL_STDOUT</b>, or <b>TCL_STDERR</b> as the <i>type</i>. The return value will be a valid channel, or NULL.</p>
<p>A new channel can be set for the standard channel specified by <i>type</i> by calling <b>Tcl_SetStdChannel</b> with a new channel or NULL in the <i>channel</i> argument. If the specified channel is closed by a later call to <b>Tcl_Close</b>, then the corresponding standard channel will automatically be set to NULL.</p>
<p>If a non-NULL value for <i>channel</i> is passed to <b>Tcl_SetStdChannel</b>, then that same value should be passed to <b>Tcl_RegisterChannel</b>, like so:</p>
 <pre>Tcl_RegisterChannel(NULL, channel);</pre> <p>This is a workaround for a misfeature in <b>Tcl_SetStdChannel</b> that it fails to do some reference counting housekeeping. This misfeature cannot be corrected without contradicting the assumptions of some existing code that calls <b>Tcl_SetStdChannel</b>.</p>
<p>If <b>Tcl_GetStdChannel</b> is called before <b>Tcl_SetStdChannel</b>, Tcl will construct a new channel to wrap the appropriate platform-specific standard file handle. If <b>Tcl_SetStdChannel</b> is called before <b>Tcl_GetStdChannel</b>, then the default channel will not be created.</p>
<p>If one of the standard channels is set to NULL, either by calling <b>Tcl_SetStdChannel</b> with a NULL <i>channel</i> argument, or by calling <b>Tcl_Close</b> on the channel, then the next call to <b>Tcl_CreateChannel</b> will automatically set the standard channel with the newly created channel. If more than one standard channel is NULL, then the standard channels will be assigned starting with standard input, followed by standard output, with standard error being last.</p>
<p>See <b>Tcl_StandardChannels</b> for a general treatise about standard channels and the behavior of the Tcl library with regard to them.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_close/">Tcl_Close</a>(3tcl), <a href="/docs/linux/man/3-tcl_createchannel/">Tcl_CreateChannel</a>(3tcl), <a href="/docs/linux/man/3-tcl_main/">Tcl_Main</a>(3tcl), <a href="/docs/linux/man/1-tclsh/">tclsh</a>(1)</p>
 <h2>KEYWORDS</h2>
<p>standard channel, standard input, standard output, standard error</p>

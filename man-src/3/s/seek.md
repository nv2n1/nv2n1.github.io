---
title: "seek(3)"
name: "seek"
section: "3"
letter: "s"
url: "/docs/linux/man/3-seek/"
description: "seek – Change the access position for an open channel"
---

<p>seek – Change the access position for an open channel</p> <h2>SYNOPSIS</h2>
<p>seek channelId offset ?origin?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Changes the current access position for <i>channelId</i>.</p>
<p><i>ChannelId</i> must be an identifier for an open channel such as a Tcl standard channel (<b>stdin</b>, <b>stdout</b>, or <b>stderr</b>), the return value from an invocation of <b>open</b> or <b>socket</b>, or the result of a channel creation command provided by a Tcl extension.</p>
<p>The <i>offset</i> and <i>origin</i> arguments specify the position at which the next read or write will occur for <i>channelId</i>. <i>Offset</i> must be an integer (which may be negative) and <i>origin</i> must be one of the following:</p>
<dl> 
<dt><b>start</b></dt> 
<dd>The new access position will be <i>offset</i> bytes from the start of the underlying file or device.</dd> 
<dt><b>current</b></dt> 
<dd>The new access position will be <i>offset</i> bytes from the current access position; a negative <i>offset</i> moves the access position backwards in the underlying file or device.</dd> 
<dt><b>end</b></dt> 
<dd>The new access position will be <i>offset</i> bytes from the end of the file or device. A negative <i>offset</i> places the access position before the end of file, and a positive <i>offset</i> places the access position after the end of file.</dd>
</dl>
<p>The <i>origin</i> argument defaults to <b>start</b>.</p>
<p>The command flushes all buffered output for the channel before the command returns, even if the channel is in non-blocking mode. It also discards any buffered and unread input. This command returns an empty string. An error occurs if this command is applied to channels whose underlying file or device does not support seeking.</p>
<p>Note that <i>offset</i> values are byte offsets, not character offsets. Both <b>seek</b> and <b>tell</b> operate in terms of bytes, not characters, unlike <b>read</b>.</p> <h2>EXAMPLES</h2>
<p>Read a file twice:</p>
 <pre>set f [open file.txt]
set data1 [read $f]
<b>seek</b> $f 0
set data2 [read $f]
close $f
# $data1 eq $data2 if the file wasn't updated</pre> <p>Read the last 10 bytes from a file:</p>
 <pre>set f [open file.data]
# This is guaranteed to work with binary data but
# may fail with other encodings...
fconfigure $f -translation binary
<b>seek</b> $f -10 end
set data [read $f 10]
close $f</pre> <h2>SEE ALSO</h2>
<p>file(3tcl), open(3tcl), close(3tcl), gets(3tcl), tell(3tcl), <a href="/docs/linux/man/3-tcl_standardchannels/">Tcl_StandardChannels</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>access position, file, seek</p>

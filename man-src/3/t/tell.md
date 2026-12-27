---
title: "tell(3)"
name: "tell"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tell/"
description: "tell – Return current access position for an open channel"
---

<p>tell – Return current access position for an open channel</p> <h2>SYNOPSIS</h2>
<p>tell channelId</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Returns an integer string giving the current access position in <i>channelId</i>. This value returned is a byte offset that can be passed to <b>seek</b> in order to set the channel to a particular position. Note that this value is in terms of bytes, not characters like <b>read</b>. The value returned is -1 for channels that do not support seeking.</p>
<p><i>ChannelId</i> must be an identifier for an open channel such as a Tcl standard channel (<b>stdin</b>, <b>stdout</b>, or <b>stderr</b>), the return value from an invocation of <b>open</b> or <b>socket</b>, or the result of a channel creation command provided by a Tcl extension.</p> <h2>EXAMPLE</h2>
<p>Read a line from a file channel only if it starts with <b>foobar</b>:</p>
 <pre># Save the offset in case we need to undo the read...
set offset [<b>tell</b> $chan]
if {[read $chan 6] eq &quot;foobar&quot;} {
    gets $chan line
} else {
    set line {}
    # Undo the read...
    seek $chan $offset
}</pre> <h2>SEE ALSO</h2>
<p>file(3tcl), open(3tcl), close(3tcl), gets(3tcl), seek(3tcl), <a href="/docs/linux/man/3-tcl_standardchannels/">Tcl_StandardChannels</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>access position, channel, seeking</p>

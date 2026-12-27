---
title: "flush(3)"
name: "flush"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flush/"
description: "flush – Flush buffered output for a channel"
---

<p>flush – Flush buffered output for a channel</p> <h2>SYNOPSIS</h2>
<p>flush channelId</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Flushes any output that has been buffered for <i>channelId</i>.</p>
<p><i>ChannelId</i> must be an identifier for an open channel such as a Tcl standard channel (<b>stdout</b> or <b>stderr</b>), the return value from an invocation of <b>open</b> or <b>socket</b>, or the result of a channel creation command provided by a Tcl extension. The channel must have been opened for writing.</p>
<p>If the channel is in blocking mode the command does not return until all the buffered output has been flushed to the channel. If the channel is in nonblocking mode, the command may return before all buffered output has been flushed; the remainder will be flushed in the background as fast as the underlying file or device is able to absorb it.</p> <h2>EXAMPLE</h2>
<p>Prompt for the user to type some information in on the console:</p>
 <pre>puts -nonewline &quot;Please type your name: &quot;
<b>flush</b> stdout
gets stdin name
puts &quot;Hello there, $name!&quot;</pre> <h2>SEE ALSO</h2>
<p>file(3tcl), open(3tcl), socket(3tcl), <a href="/docs/linux/man/3-tcl_standardchannels/">Tcl_StandardChannels</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>blocking, buffer, channel, flush, nonblocking, output</p>

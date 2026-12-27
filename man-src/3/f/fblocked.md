---
title: "fblocked(3)"
name: "fblocked"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fblocked/"
description: "fblocked – Test whether the last input operation exhausted all available input"
---

<p>fblocked – Test whether the last input operation exhausted all available input</p> <h2>SYNOPSIS</h2>
<pre><code>fblocked channelId</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fblocked</b> command returns 1 if the most recent input operation on <i>channelId</i> returned less information than requested because all available input was exhausted. For example, if <b>gets</b> is invoked when there are only three characters available for input and no end-of-line sequence, <b>gets</b> returns an empty string and a subsequent call to <b>fblocked</b> will return 1.</p>
<p><i>ChannelId</i> must be an identifier for an open channel such as a Tcl standard channel (<b>stdin</b>, <b>stdout</b>, or <b>stderr</b>), the return value from an invocation of <b>open</b> or <b>socket</b>, or the result of a channel creation command provided by a Tcl extension.</p> <h2>EXAMPLE</h2>
<p>The <b>fblocked</b> command is particularly useful when writing network servers, as it allows you to write your code in a line-by-line style without preventing the servicing of other connections. This can be seen in this simple echo-service:</p>
<p># This is called whenever a new client connects to the server proc connect {chan host port} { <br/> set clientName [format &lt;%s:%d&gt; $host $port] <br/> puts &quot;connection from $clientName&quot; <br/> fconfigure $chan -blocking 0 -buffering line <br/> fileevent $chan readable [list echoLine $chan $clientName] }</p>
<p># This is called whenever either at least one byte of input # data is available, or the channel was closed by the client. proc echoLine {chan clientName} { <br/> gets $chan line <br/> if {[eof $chan]} { <br/> puts &quot;finishing connection from $clientName&quot; <br/> close $chan <br/> } elseif {![<b>fblocked</b> $chan]} { <br/> # Didn't block waiting for end-of-line <br/> puts &quot;$clientName - $line&quot; <br/> puts $chan $line <br/> } }</p>
<p># Create the server socket and enter the event-loop to wait # for incoming connections... socket -server connect 12345 vwait forever</p> <h2>SEE ALSO</h2>
<p>gets(3tcl), open(3tcl), read(3tcl), socket(3tcl), <a href="/docs/linux/man/3-tcl_standardchannels/">Tcl_StandardChannels</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>blocking, nonblocking</p>

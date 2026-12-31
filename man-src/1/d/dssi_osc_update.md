---

title: "dssi_osc_update(1)"
name: "dssi_osc_update"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dssi_osc_update/"
description: "dssi_osc_update – send a DSSI `update' OSC request"
---

<p>dssi_osc_update – send a DSSI `update' OSC request</p> <h2>SYNOPSIS</h2>
<pre><code>dssi_osc_update &lt;OSC URL&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>dssi_osc_update</b> sends a DSSI `update' OSC request to a DSSI host, then waits for OSC responses from the host, writes any responses received to stdout, and exits when it has not received anything for five seconds. DSSI hosts should respond to an `update' request by sending the complete state of the plugin; this program can be used to retrieve and display that state.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;OSC URL&gt;</b></dt> 
<dd>The URL specifying the host and plugin, to which the request is sent. This is typically obtained from the host, perhaps from startup messages or the host's `About' dialog. For example: <br/> osc.udp://localhost:19383/dssi/test.1 <br/> osc.udp://my.host.org:10886/dssi/xsynth-dssi/Xsynth/chan00</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dssi_osc_send/">dssi_osc_send</a></b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was originally created by Mark Hymers from the help text of the application, for the Debian project (but may be freely used by others).</p>

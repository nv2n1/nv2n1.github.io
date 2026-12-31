---

title: "pw-mididump(1)"
name: "pw-mididump"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-mididump/"
description: "pw-mididump – The PipeWire MIDI dump"
---

<p>pw-mididump – The PipeWire MIDI dump</p>
 <h2>SYNOPSIS</h2>
<pre><code>pw-mididump [options] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>Dump MIDI messages to stdout.</p>

<p>When a MIDI file is given, the events inside the file are printed.</p>

<p>When no file is given, <b>pw-mididump</b> creates a PipeWire MIDI input stream and will print all MIDI events received on the port to stdout.</p>
 <h2>OPTIONS</h2>
<p><b>-r | --remote=NAME</b></p>
<p>The name the remote instance to monitor. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-cat/">pw-cat</a>(1)</b></p>

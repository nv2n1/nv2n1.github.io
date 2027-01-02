---
title: "j2amidi_bridge(1)"
name: "j2amidi_bridge"
section: "1"
letter: "j"
url: "/docs/linux/man/1-j2amidi_bridge/"
description: "j2amidi_bridge – static bridge with one ALSA input port and one JACK MIDI output port"
---

<p>j2amidi_bridge – static bridge with one ALSA input port and one JACK MIDI output port</p> <h2>SYNOPSIS</h2>
<pre><code>j2amidi_bridge [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>A single, static, one-way bridge from JACK MIDI to legacy ALSA MIDI. Mostly useful for those needing a steady bridge rather than an active briding daemon such as a2jmidid. Multiple instances of this can be run simultaneously.</p> <h2>OPTIONS</h2>
<dl> 
<dt>NAME</dt> 
<dd>names the given bridge with the name provided</dd>
</dl> <h2>AUTHOR</h2>
<p>Eric Hedekar &lt;after the beep at g mail dot nospam com&gt;</p> <h2>SEE ALSO</h2>
<p><b>a2jmidid</b>(1), <b>a2j_control</b>(1), <b>a2jmidi_bridge</b>(1)</p>

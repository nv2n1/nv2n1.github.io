---
title: "a2jmidi_bridge(1)"
name: "a2jmidi_bridge"
section: "1"
letter: "a"
url: "/docs/linux/man/1-a2jmidi_bridge/"
description: "a2jmidi_bridge – static bridge with one ALSA playback port and one JACK MIDI input port"
---

<p>a2jmidi_bridge – static bridge with one ALSA playback port and one JACK MIDI input port</p> <h2>SYNOPSIS</h2>
<pre><code>a2jmidi_bridge [NAME]</code></pre><h2>DESCRIPTION</h2>
<p>A single, static, one-way bridge from legacy ALSA MIDI to JACK MIDI. Mostly useful for those needing a steady bridge rather than an active briding daemon such as a2jmidid. Multiple instances of this can be run simultaneously.</p> <h2>OPTIONS</h2>
<dl> 
<dt>NAME</dt> 
<dd>names the given bridge with the name provided</dd>
</dl> <h2>AUTHOR</h2>
<p>Eric Hedekar &lt;after the beep at g mail dot nospam com&gt;</p> <h2>SEE ALSO</h2>
<p><b>a2jmidid</b>(1), <b>a2j_control</b>(1), <b>j2amidi_bridge</b>(1)</p>

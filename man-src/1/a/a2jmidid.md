---
title: "a2jmidid(1)"
name: "a2jmidid"
section: "1"
letter: "a"
url: "/docs/linux/man/1-a2jmidid/"
description: "a2jmidid – JACK MIDI daemon for ALSA MIDI"
---

<p>a2jmidid – JACK MIDI daemon for ALSA MIDI</p> <h2>SYNOPSIS</h2>
<pre><code>a2jmidid [-j jack-server] [e | --export-hw]</code></pre><h2>DESCRIPTION</h2>
<p>a2jmidid is a daemon that implements automatic bridging. For every ALSA sequencer port you get one jack midi port. If ALSA sequencer port is both input and output one, you get two JACK MIDI ports, one input and output.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-e | --export-hw</dt> 
<dd>forces a2jmidid to bridge hardware ports as well as software ports</dd> 
<dt>-u</dt> 
<dd>forces a2jmidid to generate non-unique port names (see NOTES)</dd> 
<dt>-j</dt> 
<dd>specifies which jack-server to use</dd>
</dl> <h2>NOTES</h2>
<p>ALSA does not guarantee client names to by unique. I.e. it is possible to have two apps that create two clients with same ALSA client name. JACK however requires port names to be unique. To ensure this uniqueness, a2jmidid will add the unique numeric ALSA client ID to the JACK port name. However this behaviour is known to be problematic when restoring connections using simplistic tools like aj-snapshot and jack_connect. In order to make them work, the -u option can be used. This option will cause a2jmidid to omit the numeric ALSA Client ID from JACK port names. In this mode, ALSA client name uniqueness must be guaranteed externally.</p>
 <h2>AUTHOR</h2>
<p>Eric Hedekar &lt;after the beep at g mail dot nospam com&gt;</p> <h2>SEE ALSO</h2>
<p><b>a2j_control</b>(1), <b>a2jmidi_bridge</b>(1), <b>j2amidi_bridge</b>(1)</p>

---
title: "jack_midi_clock(1)"
name: "jack_midi_clock"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_midi_clock/"
description: "jack_midi_clock – JACK MIDI Beat Clock Generator"
---

<p>jack_midi_clock – JACK MIDI Beat Clock Generator</p> <h2>SYNOPSIS</h2>
<pre><code>jack_midi_clock [ OPTIONS ] [JACK-port]*</code></pre><h2>DESCRIPTION</h2>
<p>jack_midi_clock - JACK app to generate MCLK from JACK transport.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> &lt;bpm&gt;, <b>--bpm</b> &lt;bpm&gt;</dt> 
<dd>default BPM (if jack timecode master in not available)</dd> 
<dt><b>-B</b>, <b>--force-bpm</b></dt> 
<dd>ignore jack timecode master</dd> 
<dt><b>-d</b> &lt;sec&gt;, <b>--resync-delay</b> &lt;sec&gt;</dt> 
<dd>seconds between 'song-position' and 'continue' message</dd> 
<dt><b>-J</b>, <b>--jitter-level</b> &lt;percent&gt;</dt> 
<dd>add artificial jitter to the signal 0..20% default: off (0)</dd> 
<dt><b>-P</b>, <b>--no-position</b></dt> 
<dd>do not send song-position (0xf2) messages</dd> 
<dt><b>-T</b>, <b>--no-transport</b></dt> 
<dd>do not send start/stop/continue messages</dd> 
<dt><b>-s</b>, <b>--strict-bpm</b></dt> 
<dd>interpret tempo strictly as beats per minute (default is quarter-notes per minute)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version information and exit</dd>
</dl>
<p>jack_midi_clock sends MIDI beat clock message if jack-transport is rolling. it also sends start, continue and stop MIDI realtime messages whenever the transport changes state (unless <b>-T</b> option is used).</p>
<p>In order for jack_midi_clock to send clock messages, a JACK timecode master must be present and provide the tempo map (bar, beat, tick). Alternatively the <b>-b</b> option can be used to set a default BPM value. If a value larger than zero is given, it will be used if no timecode master is present. Combined with the <b>-B</b> option it can used to override and ignore the JACK timecode master and only act on transport state alone.</p>
<p>Either way, jack_midi_clock will never act as timecode master itself.</p>
<p>Note that song-position information is only sent if a timecode master is present ad the <b>-P</b> option is not given.</p>
<p>To allow external synths to accurately sync to song-position, there is a two second delay between the 'song-position changed' message (which is not a MIDI realtime message) and the 'continue transport' message. This delay can be configured with the <b>-d</b> option and is only relevant for if playback starts at a bar|beat|tick other than 1|1|0 in which case a 'start' message is sent immediately.</p>
<p>jack_midi_clock runs until it receives a HUP or INT signal or jackd is terminated.</p>
<p>See also: <a href="/docs/linux/man/1-jack_transport/">jack_transport</a>(1), jack_mclk_dump(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Robin Gareus &lt;robin@gareus.org&gt; <br/> Website: https://github.com/x42/jack_midi_clock/</p> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2013 Robin Gareus &lt;robin@gareus.org&gt; <br/> Copyright © GPL 2009 Gabriel M. Beddingfield &lt;gabriel@teuton.org&gt;</p>

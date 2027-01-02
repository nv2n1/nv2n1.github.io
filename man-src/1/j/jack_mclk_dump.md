---
title: "jack_mclk_dump(1)"
name: "jack_mclk_dump"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_mclk_dump/"
description: "jack_mclk_dump – JACK MIDI Beat Clock Decoder"
---

<p>jack_mclk_dump – JACK MIDI Beat Clock Decoder</p> <h2>SYNOPSIS</h2>
<pre><code>jack_mclk_dump [ OPTIONS ] [JACK-port]</code></pre><h2>DESCRIPTION</h2>
<p>jack_mclk_dump - JACK MIDI Clock dump.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bandwidth</b> &lt;1/Hz&gt;</dt> 
<dd>DLL bandwidth in 1/Hz (default: 6.0)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-n</b>, <b>--newline</b></dt> 
<dd>print a newline after each Tick</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version information and exit</dd>
</dl>
<p>This tool subscribes to a JACK Midi Port and prints received Midi beat clock and BPM to stdout.</p>
<p>See also: jack_midi_clock(1)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Robin Gareus &lt;robin@gareus.org&gt; <br/> Website and manual: &lt;https://github.com/x42/jack_midi_clock&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2013 Robin Gareus &lt;robin@gareus.org&gt;</p>

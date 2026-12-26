---

title: "arecordmidi(1)"
name: "arecordmidi"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arecordmidi/"
description: "arecordmidi – record Standard MIDI Files"
---

<p>arecordmidi – record Standard MIDI Files</p>
 <h2>SYNOPSIS</h2>
<pre><code>arecordmidi -p client:port[,...] [options] midifile</code></pre><h2>DESCRIPTION</h2>
<p><b>arecordmidi</b> is a command-line utility that records a Standard MIDI File from one or more ALSA sequencer ports.</p>
<p>To stop recording, press Ctrl+C.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h,--help</i></dt> 
<dd>Prints a list of options.  </dd> 
<dt><i>-V,--version</i></dt> 
<dd>Prints the current version.  </dd> 
<dt><i>-l,--list</i></dt> 
<dd>Prints a list of possible input ports.  </dd> 
<dt><i>-p,--port=client:port,...</i></dt> 
<dd>Sets the sequencer port(s) from which events are recorded. <p>A client can be specified by its number, its name, or a prefix of its name. A port is specified by its number; for port 0 of a client, the &quot;:0&quot; part of the port specification can be omitted.</p>  </dd> 
<dt><i>-b,--bpm=beats</i></dt> 
<dd>Sets the musical tempo of the MIDI file, in beats per minute. The default value is 120 BPM.  </dd> 
<dt><i>-f,--fps=frames</i></dt> 
<dd>Sets the SMPTE resolution, in frames per second. Possible values are 24, 25, 29.97 (for 30 drop-frame), and 30.  </dd> 
<dt><i>-t,--ticks=ticks</i></dt> 
<dd>Sets the resolution of timestamps (ticks) in the MIDI file, in ticks per beat (when using musical tempo) or ticks per frame (when using SMPTE timing). The default value is 384 ticks/beat or 40 ticks/frame, respectively.  </dd> 
<dt><i>-s,--split-channels</i></dt> 
<dd>Specifies that the data for each MIDI channel should be written to a separate track in the MIDI file. This will result in a &quot;format 1&quot; file. Otherwise, when there is only one track, <b>arecordmidi</b> will generate a &quot;format 0&quot; file.  </dd> 
<dt><i>-m,--metronome=client:port</i></dt> 
<dd>Plays a metronome signal on the specified sequencer port. <p>Metronome sounds are played on channel 10, MIDI notes 33 &amp; 34 (GM2/GS/XG metronome standard notes), with velocity 100 and duration 1.</p>  </dd> 
<dt><i>-i,--timesig=numerator:denominator</i></dt> 
<dd>Sets the time signature for the MIDI file and metronome. <p>The time signature is specified as usual with two numbers, representing the numerator and denominator of the time signature as it would be notated. The denominator must be a power of two. Both numbers should be separated by a colon. The time signature is 4:4 by default.</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Clemens Ladisch &lt;clemens@ladisch.de&gt;</p>

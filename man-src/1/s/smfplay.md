---
title: "smfplay(1)"
name: "smfplay"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smfplay/"
description: "smfplay – play a standard MIDI file"
---

<p><code>smfplay</code> – play a standard MIDI file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>smfplay</code></td> <td>[<code>-mxy</code>] [<code>-g</code> <var>measure</var>] [<code>-d</code> <var>devname</var>] [<code>-i</code> <var>devname</var>] midifile</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>smfplay</code> utility plays a MIDI file. While playing, it can route events from one midi(4) device to another. To stop performance, send an interrupt signal to <code>smfplay</code> (for instance by pressing control ^C on the terminal). The options are as follows:</p>
<dl> 
<dt><code>-m</code></dt> 
<dd>Use metronome. The metronome will follow tempo changes and time signature changes in the midi file.</dd> 
<dt><code>-x</code></dt> 
<dd>Synchronise to an external midi(4) device. If the <code>-i</code> flag is used then playback will be synchronised to the input device else it will be synchronised to the default device.</dd> 
<dt><code>-y</code></dt> 
<dd>Send midi timing information to the default device. Useful if the output device is a slave MIDI sequencer.</dd> 
<dt><code>-g</code> <var>measure</var></dt> 
<dd>Start playback at the given measure number.</dd> 
<dt><code>-d</code> <var>filename</var></dt> 
<dd>Default midi(4) device on which to play the midi file. If not specified, the content of the <code>MIDIDEV</code> environment variable will be used instead.</dd> 
<dt><code>-i</code> <var>filename</var></dt> 
<dd>Alternate input midi(4) device. Voice events (notes, controllers, etc) received on the input device will be sent as-is to the default device. Without this flag, the default device will be used for input.</dd>
</dl>
<p>The <code>smfplay</code> utility is an interface to midish(1). If more specific features are needed, the user may consider using midish(1).</p> <h2>EXAMPLES</h2>
<p>The following will play mysong.mid on device /dev/rmidi4 and will use metronome.</p>

<p><code>$ smfplay -m -d /dev/rmidi4 mysong.mid</code></p> <h2>SEE ALSO</h2>
<p>midiplay(1), midish(1), smfrec(1), midi(4)</p>

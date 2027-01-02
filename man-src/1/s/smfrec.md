---
title: "smfrec(1)"
name: "smfrec"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smfrec/"
description: "smfrec – record a standard MIDI file"
---

<p><code>smfrec</code> – record a standard MIDI file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>smfrec</code></td> <td>[<code>-amxy</code>] [<code>-g</code> <var>measure</var>] [<code>-d</code> <var>devname</var>] [<code>-i</code> <var>devname</var>] midifile</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>smfrec</code> utility records a MIDI file. It can add recorded events on top of an existing midi file. To stop performance, send an interrupt signal to <code>smfrec</code> (for instance by pressing control ^C on the terminal). The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Append mode. Play the given midi file and append to it a new track containing recorded events.</dd> 
<dt><code>-m</code></dt> 
<dd>Use metronome.</dd> 
<dt><code>-x</code></dt> 
<dd>Synchronise to the default midi(4) device instead of using an internal clock source.</dd> 
<dt><code>-y</code></dt> 
<dd>Send midi timing information to the default device. Useful if it is a slave MIDI sequencer.</dd> 
<dt><code>-g</code> <var>measure</var></dt> 
<dd>Start playback and recording at the given measure number.</dd> 
<dt><code>-d</code> <var>filename</var></dt> 
<dd>Default midi(4) device from which to record and on which to send midi events. If not specified, the content of the <code>MIDIDEV</code> environment variable will be used instead.</dd> 
<dt><code>-i</code> <var>filename</var></dt> 
<dd>Alternate input midi(4) device. Voice events (notes, controllers, etc) received on the input device will be recorded and sent as-is to the default device. Without this flag, the default device will be used for input.</dd>
</dl>
<p>The <code>smfrec</code> utility is an interface to midish(1). If more specific features are needed, the user may consider using midish(1).</p> <h2>EXAMPLES</h2>
<p>The following will play mysong.mid and append to it recorded events from device /dev/rmidi4; metronome will be used.</p>

<p><code>$ smfrec -a -m -d /dev/rmidi4 mysong.mid</code></p> <h2>SEE ALSO</h2>
<p>midish(1), smfplay(1), midi(4)</p>

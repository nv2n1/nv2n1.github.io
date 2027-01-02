---
title: "midish(1)"
name: "midish"
section: "1"
letter: "m"
url: "/docs/linux/man/1-midish/"
description: "midish – MIDI sequencer and filter"
---

<p><code>midish</code> – MIDI sequencer and filter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>midish</code></td> <td>[<code>-bhv</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Midish is a MIDI sequencer/filter implemented as an interactive command-line interpreter. It supports:</p>

<ul> <li>Multiple MIDI devices handling</li> <li>Synchronisation to external MIDI devices</li> <li>Filtering/routing (controller mapping, keyboard splitting, ...)</li> <li>Track recording, editing, quantisation</li> <li>Import and export of standard MIDI files</li> <li>Tempo and time-signature changes, user configurable metronome</li> <li>System exclusive messages handling</li>
</ul>
<p>The options are as follows:</p>
<dl> 
<dt><code>-b</code></dt> 
<dd>Do not process $HOME/.midishrc or /etc/midishrc and stop on the first error on the standard input. Useful for scripting.</dd> 
<dt><code>-h</code></dt> 
<dd>Print usage information.</dd> 
<dt><code>-v</code></dt> 
<dd>Print additional info before each line of input, useful to front-ends and for debugging.</dd>
</dl>
<p>Once midish started, the interpreter processes the $HOME/.midishrc file (or /etc/midishrc if the latter doesn't exist) and starts prompting for commands. For further information about the syntax of <code>midish</code> refer to the “Midish user's manual”.</p> <h2>FILES</h2>
<dl> 
<dt>$HOME/.midishrc</dt> 
<dd>startup script</dd> 
<dt>/etc/midishrc</dt> 
<dd>startup script (if $HOME/.midishrc doesn't exist)</dd>
</dl> <h2>SEE ALSO</h2>
<p>midiplay(1), smfplay(1), midi(4)</p>
<p><a href="http://www.midish.org/manual.html">User's manual and tutorial</a></p>

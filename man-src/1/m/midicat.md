---
title: "midicat(1)"
name: "midicat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-midicat/"
description: "midicat – send to or receive from MIDI ports"
---

<p><code>midicat</code> – send to or receive from MIDI ports</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>midicat</code></td> <td>[<code>-d</code>] [<code>-i</code> <var>file</var>] [<code>-o</code> <var>file</var>] [<code>-q</code> <var>port</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>midicat</code> utility receives MIDI data from the given input MIDI port and/or sends it to the given output MIDI port. The options are as follows:</p>
<dl> 
<dt><code>-d</code></dt> 
<dd>Dump transferred data in hex on stderr.</dd> 
<dt><code>-i</code> <var>file</var></dt> 
<dd>Read MIDI data from this file instead of receiving it from the MIDI port. If the option argument is ‘-’ then standard input will be used.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Write MIDI data to this file instead of sending it to the MIDI port. If the option argument is ‘-’ then standard output will be used.</dd> 
<dt><code>-q</code> <var>port</var></dt> 
<dd>Use this sndio(7) MIDI port for input/output. If the option is used twice, the first one specifies the input port and the second one the output port.</dd>
</dl>
<p>If no files are specified, then <code>midicat</code> transfers data from the MIDI input port to the MIDI output port.</p> <h2>EXAMPLES</h2>
<p>Send the given file to rmidi/0:</p> <pre>$ midicat -i file.syx -q rmidi/0</pre> <p>Dump data received from rmidi/0 to stderr:</p> <pre>$ midicat -d -q rmidi/0 -o /dev/null</pre> <p>Send data from rmidi/0 to midithru/0:</p> <pre>$ midicat -q rmidi/0 -q midithru/0</pre> <h2>SEE ALSO</h2>
<p>midi(4), sndio(7), sndiod(8)</p>

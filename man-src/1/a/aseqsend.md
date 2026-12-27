---
title: "aseqsend(1)"
name: "aseqsend"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aseqsend/"
description: "aseqsend – send arbitrary messages to selected ALSA MIDI seqencer port"
---

<p>aseqsend – send arbitrary messages to selected ALSA MIDI seqencer port</p>
 <h2>SYNOPSIS</h2>
<pre><code>aseqsend -p client:port -s file-name
aseqsend -p client:port "hex encoded byte-string"</code></pre><h2>DESCRIPTION</h2>
<p><b>aseqsend</b> is a command-line utility which allows one to send SysEx (system exclusive) data to ALSA MIDI sequencer port. It can also send any other MIDI commands. Messages to be sent can be given in the last argument as hex encoded byte string or can be read from raw binary file. When sending several SysEx messages at once there is a delay of 1ms after each message as default and can be set to different value with option -i.</p>
<p>A client can be specified by its number, its name, or a prefix of its name. A port is specified by its number; for port 0 of a client, the &quot;:0&quot; part of the port specification can be omitted.</p>
<p><b>aseqsend</b> can send UMP packets as MIDI 2.0 device by specifying via -u option as well, while the default operation is the legacy MIDI 1.0 byte stream.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Prints a list of options.  </dd> 
<dt><i>-V, --version</i></dt> 
<dd>Prints the current version.  </dd> 
<dt><i>-l, --list</i></dt> 
<dd>Prints a list of possible output ports.  </dd> 
<dt><i>-v, --verbose</i></dt> 
<dd>Prints number of bytes actually sent  </dd> 
<dt><i>-p, --port=client:port</i></dt> 
<dd>Target port by number or name  </dd> 
<dt><i>-s, --file=filename</i></dt> 
<dd>Send raw binary data from given file name  </dd> 
<dt><i>-i, --interval=msec</i></dt> 
<dd>Interval between SysEx messages in milliseconds  </dd> 
<dt><i>-u, --ump=version</i></dt> 
<dd>Specify the MIDI version. 0 for the legacy MIDI 1.0 (default), 1 for UMP MIDI 1.0 protocol and 2 for UMP MIDI 2.0 protocol. <p>When UMP MIDI 1.0 or MIDI 2.0 protocol is specified, <b>aseqsend</b> reads the input as raw UMP packets, 4 each byte in big endian.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>aseqsend -p 128:0 &quot;F0 41 10 00 00 64 12 18 00 21 06 59 41 59 4E F7&quot;</b></p>
<p><b>aseqsend -p 128:0 -s I7BulkDump.syx</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aseqdump/">aseqdump</a>(1)</b></p>
 <h2>AUTHOR</h2>
<p>Miroslav Kovac &lt;mixxoo@gmail.com&gt;</p>

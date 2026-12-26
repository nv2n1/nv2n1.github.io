---

title: "aseqdump(1)"
name: "aseqdump"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aseqdump/"
description: "aseqdump – show the events received at an ALSA sequencer port"
---

<p>aseqdump – show the events received at an ALSA sequencer port</p>
 <h2>SYNOPSIS</h2>
<pre><code>aseqdump [-p client:port,...]</code></pre><h2>DESCRIPTION</h2>
<p><b>aseqdump</b> is a command-line utility that prints the sequencer events it receives as text.</p>
<p>To stop receiving, press Ctrl+C.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h,--help</i></dt> 
<dd>Prints a list of options.  </dd> 
<dt><i>-V,--version</i></dt> 
<dd>Prints the current version.  </dd> 
<dt><i>-l,--list</i></dt> 
<dd>Prints a list of possible input ports.  </dd> 
<dt><i>-u,--ump=version</i></dt> 
<dd>Sets the client MIDI version. 0 is for legacy mode, 1 is UMP MIDI 1.0 mode, and 2 is UMP MIDI 2.0 mode.  </dd> 
<dt><i>-r,--raw</i></dt> 
<dd>Suppress the automatic conversion of events among UMP and legacy clients.  </dd> 
<dt><i>-R,--raw-view</i></dt> 
<dd>Shows the raw values as is. The channel numbers and UMP group numbers are 0-based in this mode. This is the default behavior.  </dd> 
<dt><i>-N,--normalized-view</i></dt> 
<dd>Shows the normalized values to be aligned with MIDI 1.0. The channel numbers and UMP group numbers are shown as 1-based values, i.e. 1 is the lowest number. The velocity and data values are normalized between 0 and 127. The values for MIDI 2.0 are shown with two digits decimal points (from 0.00 to 127.00). The pitch wheel is normalized between -8192 to 8192, too.  </dd> 
<dt><i>-P,--percent-view</i></dt> 
<dd>Shows the values in percentage. The channel numbers and UMP group numbers are shown as 1-based values in this mode, too. The velocity and data values are normalized between 0 and 100%, shown with two digits decimal points. The pitch wheel is normalized between -100% to 100%, too.  </dd> 
<dt><i>-p,--port=client:port,...</i></dt> 
<dd>Sets the sequencer port(s) from which events are received. <p>A client can be specified by its number, its name, or a prefix of its name. A port is specified by its number; for port 0 of a client, the &quot;:0&quot; part of the port specification can be omitted.</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Clemens Ladisch &lt;clemens@ladisch.de&gt;</p>

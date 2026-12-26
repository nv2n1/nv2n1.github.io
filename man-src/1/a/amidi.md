---

title: "amidi(1)"
name: "amidi"
section: "1"
letter: "a"
url: "/docs/linux/man/1-amidi/"
description: "amidi – read from and write to ALSA RawMIDI ports"
---

<p>amidi – read from and write to ALSA RawMIDI ports</p>
 <h2>SYNOPSIS</h2>
<pre><code>amidi [-p port] [-s file | -S data]
    [-r file] [-d] [-t seconds] [-a]</code></pre><h2>DESCRIPTION</h2>
<p><b>amidi</b> is a command-line utility which allows one to receive and send SysEx (system exclusive) data from/to external MIDI devices. It can also send any other MIDI commands.</p>
<p><b>amidi</b> handles only files containing raw MIDI commands, without timing information. <b>amidi</b> does not support Standard MIDI (.mid) files, but <b><a href="/docs/linux/man/1-aplaymidi/">aplaymidi</a>(1)</b> and <b><a href="/docs/linux/man/1-arecordmidi/">arecordmidi</a>(1)</b> do.</p>
 <h2>OPTIONS</h2>
<p>Use the <i>-h,</i> <i>-V,</i> <i>-l,</i> or <i>-L</i> options to display information; or use at least one of the <i>-s,</i> <i>-r,</i> <i>-S,</i> or <i>-d</i> options to specify what data to send or receive.</p>

<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Help: prints a list of options.  </dd> 
<dt><i>-V, --version</i></dt> 
<dd>Prints the current version.  </dd> 
<dt><i>-l, --list-devices</i></dt> 
<dd>Prints a list of all hardware MIDI ports.  </dd> 
<dt><i>-x, --list-inactive</i></dt> 
<dd>Use together with <i>-l</i> option. Print all MIDI ports including inactive ports.  </dd> 
<dt><i>-L, --list-rawmidis</i></dt> 
<dd>Prints all RawMIDI definitions. (used when debugging configuration files)  </dd> 
<dt><i>-p, --port=name</i></dt> 
<dd>Sets the name of the ALSA RawMIDI port to use. If this is not specified, <b>amidi</b> uses the default port defined in the configuration file (the default for this is port 0 on card 0, which may not exist).  </dd> 
<dt><i>-s, --send=filename</i></dt> 
<dd>Sends the contents of the specified file to the MIDI port. The file must contain raw MIDI commands (e.g. a .syx file); for Standard MIDI (.mid) files, use <b><a href="/docs/linux/man/1-aplaymidi/">aplaymidi</a>(1).</b>  </dd> 
<dt><i>-r, --receive=filename</i></dt> 
<dd>Writes data received from the MIDI port into the specified file. The file will contain raw MIDI commands (such as in a .syx file); to record a Standard MIDI (.mid) file, use <b><a href="/docs/linux/man/1-arecordmidi/">arecordmidi</a>(1).</b> <p><b>amidi</b> will filter out any Active Sensing and Clock bytes (FEh, F8h), unless the <i>-a</i> or <i>-c</i> options have been given.</p>  </dd> 
<dt><i>-S, --send-hex=&quot;...&quot;</i></dt> 
<dd>Sends the bytes specified as hexadecimal numbers to the MIDI port.  </dd> 
<dt><i>-d, --dump</i></dt> 
<dd>Prints data received from the MIDI port as hexadecimal bytes. Active Sensing and Clock bytes (FEh, F8h) will not be shown, unless the <i>-a</i> or <i>-c</i> options have been given. <p>This option is useful for debugging.</p>  </dd> 
<dt><i>-t, --timeout=seconds</i></dt> 
<dd>Stops receiving data when no data has been received for the specified amount of time. <p>If this option has not been given, you must press Ctrl+C (or kill <b>amidi)</b> to stop receiving data.</p>  </dd> 
<dt><i>-a, --active-sensing</i></dt> 
<dd>Does not ignore Active Sensing bytes (FEh) when saving or printing received MIDI commands.  </dd> 
<dt><i>-c, --clock</i></dt> 
<dd>Does not ignore Clock bytes (F8h) when saving or printing received MIDI commands.  </dd> 
<dt><i>-i, --sysex-interval=mseconds</i></dt> 
<dd>Adds a delay in between each SysEx message sent to a device. It is useful when sending firmware updates via SysEx messages to a remote device.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>amidi -p hw:0 -s my_settings.syx</b></dt> 
<dd>will send the MIDI commands in <i>my_settings.syx</i> to port <i>hw:0.</i>  </dd> 
<dt><b>amidi -p hw:1,0,0 -s firmware.syx -i 100</b></dt> 
<dd>will send the MIDI commands in <i>firmware.syx</i> to port <i>hw:1,0,0</i> with 100 milliseconds delay in between each SysEx message.  </dd> 
<dt><b>amidi -S 'F0 43 10 4C 00 00 7E 00 F7'</b></dt> 
<dd>sends an XG Reset to the default port.  </dd> 
<dt><b>amidi -p hw:1,2 -S F0411042110C000000000074F7 -r dump.syx -t 1</b></dt> 
<dd>sends a “Parameter Dump Request” to a GS device, saves the received parameter data to the file <i>dump.syx,</i> and stops after the device has finished sending data (when no data has been received for one second).  </dd> 
<dt><b>amidi -p virtual -d</b></dt> 
<dd>creates a virtual RawMIDI port and prints all data sent to this port.  </dd>
</dl> <h2>FILES</h2>
<p><i>/usr/share/alsa/alsa.conf</i> default rawmidi definitions <br/> <i>/etc/asound.conf</i> system-wide rawmidi definitions <br/> <i>~/.asoundrc</i> user specific rawmidi definitions</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-aplaymidi/">aplaymidi</a>(1) <br/> <a href="/docs/linux/man/1-arecordmidi/">arecordmidi</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Clemens Ladisch &lt;clemens@ladisch.de&gt;</p>

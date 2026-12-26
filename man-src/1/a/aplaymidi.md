---

title: "aplaymidi(1)"
name: "aplaymidi"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aplaymidi/"
description: "aplaymidi – play Standard MIDI Files"
---

<p>aplaymidi – play Standard MIDI Files</p>
 <h2>SYNOPSIS</h2>
<pre><code>aplaymidi -p client:port[,...] [-d delay] midifile ...</code></pre><h2>DESCRIPTION</h2>
<p><b>aplaymidi</b> is a command-line utility that plays the specified MIDI file(s) to one or more ALSA sequencer ports.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Prints a list of options.  </dd> 
<dt><i>-V, --version</i></dt> 
<dd>Prints the current version.  </dd> 
<dt><i>-l, --list</i></dt> 
<dd>Prints a list of possible output ports.  </dd> 
<dt><i>-p, --port=client:port,...</i></dt> 
<dd>Sets the sequencer port(s) to which the events in the MIDI file(s) are sent.  </dd> 
<dt><i>-u, --ump=version</i></dt> 
<dd>Changes the sequencer client to the given MIDI version and outputs via the UMP packets instead of legacy sequencer events. As of now, the only supported version is 1. <p>A client can be specified by its number, its name, or a prefix of its name. A port is specified by its number; for port 0 of a client, the &quot;:0&quot; part of the port specification can be omitted.</p> <p>Multiple ports can be specified to allow playback of MIDI file(s) that contain events for multiple devices (ports), as specified by &quot;Port Number&quot; meta events.</p> <p>For compatibility with <b>pmidi(1),</b> the port specification is taken from the <i>ALSA_OUTPUT_PORTS</i> environment variable if none is given on the command line.</p>  </dd> 
<dt><i>-d, --delay=seconds</i></dt> 
<dd>Specifies how long to wait after the end of each MIDI file, to allow the last notes to die away.  </dd>
</dl> <h2>BUGS</h2>
<p><b>aplaymidi</b> handles &quot;Port Number&quot; meta events, but not &quot;Port Name&quot; meta events.</p>
 <h2>SEE ALSO</h2>
<p>pmidi(1) <br/> playmidi(1)</p>
 <h2>AUTHOR</h2>
<p>Clemens Ladisch &lt;clemens@ladisch.de&gt;</p>

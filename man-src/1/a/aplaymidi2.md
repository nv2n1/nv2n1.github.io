---
title: "aplaymidi2(1)"
name: "aplaymidi2"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aplaymidi2/"
description: "aplaymidi2 – play MIDI Clip Files"
---

<p>aplaymidi2 – play MIDI Clip Files</p>
 <h2>SYNOPSIS</h2>
<pre><code>aplaymidi2 -p client:port[,...] midi2file ...</code></pre><h2>DESCRIPTION</h2>
<p><b>aplaymidi2</b> is a command-line utility that plays the specified MIDI Clip file(s) to one or more ALSA sequencer ports.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Prints a list of options.  </dd> 
<dt><i>-V, --version</i></dt> 
<dd>Prints the current version.  </dd> 
<dt><i>-p, --port=client:port,...</i></dt> 
<dd>Sets the sequencer port(s) to which the events in the MIDI Clip file(s) are sent. <p>A client can be specified by its number, its name, or a prefix of its name. A port is specified by its number; for port 0 of a client, the &quot;:0&quot; part of the port specification can be omitted.</p> <p>Multiple ports can be specified to allow playback of MIDI Clip file(s) that contain events for multiple devices (ports) corresponding to the multiple UMP Groups.</p> <p>For compatibility with <b>pmidi(1),</b> the port specification is taken from the <i>ALSA_OUTPUT_PORTS</i> environment variable if none is given on the command line.</p> <p><b>aplaymidi2</b> supports only basic UMP events: in addition to the standard MIDI1 and MIDI2 CVMs and 7bit SysEx, only the following are supported: DCTPQ, DC, Set Tempo, Start Clip, End Clip. Lyrics and other meta data in Flex Data are printed, too, unless <i>-s</i> option is given.</p> <p>The multiple output ports are useful when the given MIDI Clip file contains the UMP packets for multiple Groups. When the destination port is a UMP MIDI 2.0 port, the single connection should suffice, though, since a MIDI 2.0 port can process the inputs for multiple Groups. For other cases (e.g. connecting to a legacy MIDI port), you would need to specify the destination port per Group. If undefined, it's sent to the first destination port as default.</p>  </dd> 
<dt><i>-d, --delay=seconds</i></dt> 
<dd>Specifies how long to wait after the end of each MIDI Clip file, to allow the last notes to die away. Default is 2 seconds.  </dd> 
<dt><i>-s, --silent</i></dt> 
<dd>Don't show message texts.  </dd> 
<dt><i>-a, --passall</i></dt> 
<dd>Pass all UMP packets as is. <p>As default, <b>aplaymidi2</b> passes only MIDI1 and MIDI2 channel voice messages and process other UMP packets internally. With this option, it passes all UMP packets to the target.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>pmidi(1) <br/> <a href="/docs/linux/man/1-aplaymidi/">aplaymidi</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Takashi Iwai &lt;tiwai@suse.de&gt;</p>

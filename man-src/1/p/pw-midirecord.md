---

title: "pw-midirecord(1)"
name: "pw-midirecord"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pw-midirecord/"
description: "pw-cat – Play and record media with PipeWire"
---

<p>pw-cat – Play and record media with PipeWire</p>
 <h2>SYNOPSIS</h2>
<p>pw-cat [options] [FILE | -]</p><p>pw-play [options] [FILE | -]</p><p>pw-record [options] [FILE | -]</p><p>pw-midiplay [options] [FILE | -]</p><p>pw-midirecord [options] [FILE | -]</p><p>pw-midi2play [options] [FILE | -]</p><p>pw-midi2record [options] [FILE | -]</p><p>pw-dsdplay [options] [FILE | -]</p><h2>DESCRIPTION</h2>
<p><b>pw-cat</b> is a simple tool for playing back or capturing raw or encoded media files on a PipeWire server. It understands all audio file formats supported by libsndfile for PCM capture and playback. When no container is specified for capturing PCM, the filename extension is used to guess the file format with the WAV file format as the default.</p>

<p>It understands standard MIDI files and MIDI 2.0 clip files for playback and recording. This tool will not render MIDI files, it will simply make the MIDI events available to the graph. You need a MIDI renderer such as qsynth, timidity or a hardware MIDI renderer to hear the MIDI.</p>

<p>DSD playback is supported with the DSF file format. This tool will only work with native DSD capable hardware and will produce an error when no such hardware was found.</p>

<p>When the <i>FILE</i> is - input will be from STDIN. If no format is specified, libsndfile will attempt to parse and stream the format from STDIN. For some formats, this is not possible and libsndfile will give an error. Raw, MIDI and DSD formats are all streamable from STDIN.</p>

<p>When the <i>FILE</i> is - output will be to STDOUT. If no format is specified, libsndfile is instructed to output the .au format, which is streamble and preserves the format, rate and channels. Raw and DSD formats are all streamable to STDOUT.</p>
 <h2>OPTIONS</h2>
<p><b>-h | --help</b></p>
<p>Show help.</p>
<p><b>--version</b></p>
<p>Show version information.</p>
<p><b>-v | --verbose</b></p>
<p>Verbose operation.</p>
<p><b>-R | --remote=NAME</b></p>
<p>The name the <i>remote</i> instance to connect to. If left unspecified, a connection is made to the default PipeWire instance.</p>
<p><b>-p | --playback</b></p>
<p>Playback mode. Read data from the specified file, and play it back. If the tool is called under the name <b>pw-play</b>, <b>pw-midiplay</b> or <b>pw-midi2play</b> this is the default.</p>
<p><b>-r | --record</b></p>
<p>Recording mode. Capture data and write it to the specified file. If the tool is called under the name <b>pw-record</b>, <b>pw-midirecord</b> or <b>pw-midi2record</b> this is the default.</p>
<p><b>-m | --midi</b></p>
<p>MIDI mode. <i>FILE</i> is a MIDI file. If the tool is called under the name <b>pw-midiplay</b> or <b>pw-midirecord</b> this is the default. Note that this program will <i>not</i> render the MIDI events into audible samples, it will simply provide the MIDI events in the graph. You need a separate MIDI renderer such as qsynth, timidity or a hardware renderer to hear the MIDI.</p>
<p><b>-c | --midi-clip</b></p>
<p>MIDI 2.0 clip mode. <i>FILE</i> is a MIDI 2.0 clip file. If the tool is called under the name <b>pw-midi2play</b> or <b>pw-midi2record</b> this is the default. Note that this program will <i>not</i> render the MIDI events into audible samples, it will simply provide the MIDI events in the graph. You need a separate MIDI renderer such as qsynth, timidity or a hardware renderer to hear the MIDI.</p>
<p><b>-d | --dsd</b></p>
<p>DSD mode. <i>FILE</i> is a DSF file. If the tool is called under the name <b>pw-dsdplay</b> this is the default. Note that this program will <i>not</i> render the DSD audio. You need a DSD capable device to play DSD content or this program will exit with an error.</p>
<p><b>-s | --sysex</b></p>
<p>SysEx mode. <i>FILE</i> is a File that contains a raw SysEx MIDI message. If the tool is called under the name <b>pw-sysex</b> this is the default. The File is read and sent as a MIDI control message into the graph.</p>
<p><b>--media-type=VALUE</b></p>
<p>Set the media type property (default Audio/Midi depending on mode). The media type is used by the session manager to select a suitable target to link to.</p>
<p><b>--media-category=VALUE</b></p>
<p>Set the media category property (default Playback/Capture depending on mode). The media type is used by the session manager to select a suitable target to link to.</p>
<p><b>--media-role=VALUE</b></p>
<p>Set the media role property (default Music). The media type is used by the session manager to select a suitable target to link to.</p>
<p><b>--target=VALUE</b></p>
<p>Set a node target (default auto). The value can be:</p>
<ul> <li><b>auto</b>: Automatically select (Default)</li> <li><b>0</b>: Don't try to link this node</li> <li><b>&lt;id&gt;</b>: The object.serial or the node.name of a target node</li>
</ul> <p><b>--latency=VALUE[</b><i>units</i><b>]</b><i></i></p>
<p>Set the node latency (default 100ms)</p>
<p>The latency determines the minimum amount of time it takes for a sample to travel from application to device (playback) and from device to application (capture).</p>

<p>The latency determines the size of the buffers that the application will be able to fill. Lower latency means smaller buffers but higher overhead. Higher latency means larger buffers and lower overhead.</p>

<p>Units can be <b>s</b> for seconds, <b>ms</b> for milliseconds, <b>us</b> for microseconds, <b>ns</b> for nanoseconds. If no units are given, the latency value is samples with the samplerate of the file.</p> <p><b>-P | --properties=VALUE</b></p>
<p>Set extra stream properties as a JSON object.</p>
<p><b>-q | --quality=VALUE</b></p>
<p>Resampler quality. When the samplerate of the source or destination file does not match the samplerate of the server, the data will be resampled. Higher quality uses more CPU. Values between 0 and 15 are allowed, the default quality is 4.</p>
<p><b>-a | --raw</b></p>
<p>Raw samples will be read or written. The --rate, --format, --channels and --channelmap can be used to specify the raw format.</p>
<p><b>-M | --force-midi</b></p>
<p>Force midi format, one of &quot;midi&quot; or &quot;ump&quot;, (default ump). When reading or writing midi, for one of midi or UMP.</p>
<p><b>-n | --sample-count=COUNT</b></p>
<p>Stop after COUNT samples.</p>
<p><b>--rate=VALUE</b></p>
<p>The sample rate, default 48000.</p>
<p><b>--channels=VALUE</b></p>
<p>The number of channels, default 2.</p>
<p><b>--channel-map=VALUE</b></p>
<p>The channelmap. Possible values include are either a channel layout such as <b>mono</b>, <b>stereo</b>, <b>surround-21</b>, <b>quad</b>, <b>surround-22</b>, <b>surround-40</b>, or comma separated array of channel names such as <b>FL,FR</b>. See --list-layouts and --list-channel-names to get a complete list of possible values.</p>
<p><b>--list-layouts</b></p>
<p>List all known channel layouts. One of these can be used as the --channel-map value.</p>
<p><b>--list-channel-names</b></p>
<p>List all known channel names. An array of these can be used as the --channel-map value.</p>
<p><b>--format=VALUE</b></p>
<p>The sample format to use. Some possible values include: <b>u8</b>, <b>s8</b>, <b>s16</b> (default), <b>s24</b>, <b>s32</b>, <b>f32</b>, <b>f64</b>. See --list-formats to get a complete list of values.</p>
<p><b>--list-formats</b></p>
<p>List all known format values.</p>
<p><b>--container=VALUE</b></p>
<p>Specify the container to use when saving. This is usually guessed from the filename extension but can be specified explicitly. When using STDOUT and no container is specified, the AU container will be used. Then using a filename and the container was not specified and it could not be derived from the filename, the WAV container is used.</p>
<p><b>--list-containers</b></p>
<p>List all known container values.</p>
<p><b>--volume=VALUE</b></p>
<p>The stream volume, default 1.000. Depending on the locale you have configured, &quot;,&quot; or &quot;.&quot; may be used as a decimal separator. Check with <b>locale</b> command.</p> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/1-pw-mon/">pw-mon</a>(1)</b>,</p>

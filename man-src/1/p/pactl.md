---

title: "pactl(1)"
name: "pactl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pactl/"
description: "pactl – Control a running PulseAudio sound server"
---

<p>pactl – Control a running PulseAudio sound server</p> <h2>SYNOPSIS</h2>
<p>pactl [options] COMMAND [ARGS ...]</p><p>pactl --help</p><p>pactl --version</p><h2>DESCRIPTION</h2>
<p><i>pactl</i> can be used to issue control commands to the PulseAudio sound server.</p>
<p><i>pactl</i> only exposes a subset of the available operations. For the full set use the <b><a href="/docs/linux/man/1-pacmd/">pacmd</a>(1)</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-s | --server</b><i>=SERVER</i></dt> 
<dd>Choose the server to connect to.</dd> 
<dt><b>-f | --format</b><i>=FORMAT</i></dt> 
<dd>Choose output format, available options are &quot;text&quot; or &quot;json&quot;.</dd> 
<dt><b>-n | --client-name</b><i>=NAME</i></dt> 
<dd>Specify the client name <i>pactl</i> shall pass to the server when connecting.</dd>
</dl> <h2>COMMANDS</h2>
<p>When supplied as arguments to the commands below, the special names @DEFAULT_SINK@, @DEFAULT_SOURCE@ and @DEFAULT_MONITOR@ can be used to specify the default sink, source and monitor respectively.</p>
<dl> 
<dt><b>stat</b></dt> 
<dd>Dump a few statistics about the memory usage of the PulseAudio daemon.</dd> 
<dt><b>info</b></dt> 
<dd>Dump some info about the PulseAudio daemon.</dd> 
<dt><b>list</b> [<i>short</i>] [<i>TYPE</i>]</dt> 
<dd>Dump all currently loaded modules, available sinks, sources, streams, etc. <i>TYPE</i> must be one of: modules, sinks, sources, sink-inputs, source-outputs, clients, samples, cards, message-handlers. If not specified, all info is listed with the exception of the message-handlers. If short is given, output is in a tabular format, for easy parsing by scripts.</dd> 
<dt><b>exit</b></dt> 
<dd>Asks the PulseAudio server to terminate.</dd> 
<dt><b>upload-sample</b> <i>FILENAME</i> [<i>NAME</i>]</dt> 
<dd>Upload a sound from the specified audio file into the sample cache. The file types supported are those understood by <i>libsndfile</i>. The sample in the cache is named after the audio file, unless the name is explicitly specified.</dd> 
<dt><b>play-sample</b> <i>NAME</i> [<i>SINK</i>]</dt> 
<dd>Play the specified sample from the sample cache. It is played on the default sink, unless the symbolic name or the numerical index of the sink to play it on is specified.</dd> 
<dt><b>remove-sample</b> <i>NAME</i></dt> 
<dd>Remove the specified sample from the sample cache.</dd> 
<dt><b>load-module</b> <i>NAME</i> [<i>ARGUMENTS ...</i>]</dt> 
<dd>Load the specified module with the specified arguments into the running sound server. Prints the numeric index of the module just loaded to STDOUT. You can use it to unload the module later.</dd> 
<dt><b>unload-module</b> <i>ID|NAME</i></dt> 
<dd>Unload the module instance identified by the specified numeric index or unload all modules by the specified name.</dd> 
<dt><b>move-sink-input</b> <i>ID</i> <i>SINK</i></dt> 
<dd>Move the specified playback stream (identified by its numerical index) to the specified sink (identified by its symbolic name or numerical index).</dd> 
<dt><b>move-source-output</b> <i>ID</i> <i>SOURCE</i></dt> 
<dd>Move the specified recording stream (identified by its numerical index) to the specified source (identified by its symbolic name or numerical index).</dd> 
<dt><b>suspend-sink</b> <i>SINK</i> <i>true|false</i></dt> 
<dd>Suspend or resume the specified sink (which may be specified either by its symbolic name or numerical index), depending whether true (suspend) or false (resume) is passed as last argument. Suspending a sink will pause all playback. Depending on the module implementing the sink this might have the effect that the underlying device is closed, making it available for other applications to use. The exact behaviour depends on the module.</dd> 
<dt><b>suspend-source</b> <i>SOURCE</i> <i>true|false</i></dt> 
<dd>Suspend or resume the specified source (which may be specified either by its symbolic name or numerical index), depending whether true (suspend) or false (resume) is passed as last argument. Suspending a source will pause all capturing. Depending on the module implementing the source this might have the effect that the underlying device is closed, making it available for other applications to use. The exact behaviour depends on the module.</dd> 
<dt><b>set-card-profile</b> <i>CARD</i> <i>PROFILE</i></dt> 
<dd>Set the specified card (identified by its symbolic name or numerical index) to the specified profile (identified by its symbolic name).</dd> 
<dt><b>get-default-sink</b></dt> 
<dd>Returns the symbolic name of the default sink.</dd> 
<dt><b>set-default-sink</b> <i>SINK</i></dt> 
<dd>Make the specified sink (identified by its symbolic name or numerical index) the default sink. Use the special name @NONE@ to unset the user defined default sink. This will make pulseaudio return to the default sink selection based on sink priority.</dd> 
<dt><b>set-sink-port</b> <i>SINK</i> <i>PORT</i></dt> 
<dd>Set the specified sink (identified by its symbolic name or numerical index) to the specified port (identified by its symbolic name).</dd> 
<dt><b>get-default-source</b></dt> 
<dd>Returns the symbolic name of the default source.</dd> 
<dt><b>set-default-source</b> <i>SOURCE</i></dt> 
<dd>Make the specified source (identified by its symbolic name or numerical index) the default source. Use the special name @NONE@ to unset the user defined default source. This will make pulseaudio return to the default source selection based on source priority.</dd> 
<dt><b>set-source-port</b> <i>SOURCE</i> <i>PORT</i></dt> 
<dd>Set the specified source (identified by its symbolic name or numerical index) to the specified port (identified by its symbolic name).</dd> 
<dt><b>set-port-latency-offset</b> <i>CARD</i> <i>PORT</i> <i>OFFSET</i></dt> 
<dd>Set a latency offset to a specified port (identified by its symbolic name) that belongs to a card (identified by its symbolic name or numerical index). <i>OFFSET</i> is a number which represents the latency offset in microseconds</dd> 
<dt><b>get-sink-volume</b> <i>SINK</i></dt> 
<dd>Get the volume of the specified sink (identified by its symbolic name or numerical index) displayed in the same format as the `info` command.</dd> 
<dt><b>set-sink-volume</b> <i>SINK</i> <i>VOLUME [VOLUME ...]</i></dt> 
<dd>Set the volume of the specified sink (identified by its symbolic name or numerical index). <i>VOLUME</i> can be specified as an integer (e.g. 2000, 16384), a linear factor (e.g. 0.4, 1.100), a percentage (e.g. 10%, 100%) or a decibel value (e.g. 0dB, 20dB). If the volume specification start with a + or - the volume adjustment will be relative to the current sink volume. A single volume value affects all channels; if multiple volume values are given their number has to match the sink's number of channels.</dd> 
<dt><b>get-source-volume</b> <i>SOURCE</i></dt> 
<dd>``` Get the volume of the specified source (identified by its symbolic name or numerical index) displayed in the same format as the `info` command.</dd> 
<dt><b>set-source-volume</b> <i>SOURCE</i> <i>VOLUME [VOLUME ...]</i></dt> 
<dd>Set the volume of the specified source (identified by its symbolic name or numerical index). <i>VOLUME</i> can be specified as an integer (e.g. 2000, 16384), a linear factor (e.g. 0.4, 1.100), a percentage (e.g. 10%, 100%) or a decibel value (e.g. 0dB, 20dB). If the volume specification start with a + or - the volume adjustment will be relative to the current source volume. A single volume value affects all channels; if multiple volume values are given their number has to match the source's number of channels.</dd> 
<dt><b>set-sink-input-volume</b> <i>INPUT</i> <i>VOLUME [VOLUME ...]</i></dt> 
<dd>Set the volume of the specified sink input (identified by its numerical index). <i>VOLUME</i> can be specified as an integer (e.g. 2000, 16384), a linear factor (e.g. 0.4, 1.100), a percentage (e.g. 10%, 100%) or a decibel value (e.g. 0dB, 20dB). If the volume specification start with a + or - the volume adjustment will be relative to the current sink input volume. A single volume value affects all channels; if multiple volume values are given their number has to match the sink input's number of channels.</dd> 
<dt><b>set-source-output-volume</b> <i>OUTPUT</i> <i>VOLUME [VOLUME ...]</i></dt> 
<dd>Set the volume of the specified source output (identified by its numerical index). <i>VOLUME</i> can be specified as an integer (e.g. 2000, 16384), a linear factor (e.g. 0.4, 1.100), a percentage (e.g. 10%, 100%) or a decibel value (e.g. 0dB, 20dB). If the volume specification start with a + or - the volume adjustment will be relative to the current source output volume. A single volume value affects all channels; if multiple volume values are given their number has to match the source output's number of channels.</dd> 
<dt><b>get-sink-mute</b> <i>SINK</i></dt> 
<dd>Get the mute status of the specified sink (identified by its symbolic name or numerical index).</dd> 
<dt><b>set-sink-mute</b> <i>SINK</i> <i>1|0|toggle</i></dt> 
<dd>Set the mute status of the specified sink (identified by its symbolic name or numerical index).</dd> 
<dt><b>get-source-mute</b> <i>SOURCE</i></dt> 
<dd>Get the mute status of the specified source (identified by its symbolic name or numerical index).</dd> 
<dt><b>set-source-mute</b> <i>SOURCE</i> <i>1|0|toggle</i></dt> 
<dd>Set the mute status of the specified source (identified by its symbolic name or numerical index).</dd> 
<dt><b>set-sink-input-mute</b> <i>INPUT</i> <i>1|0|toggle</i></dt> 
<dd>Set the mute status of the specified sink input (identified by its numerical index).</dd> 
<dt><b>set-source-output-mute</b> <i>OUTPUT</i> <i>1|0|toggle</i></dt> 
<dd>Set the mute status of the specified source output (identified by its numerical index).</dd> 
<dt><b>set-sink-formats</b> <i>SINK</i> <i>FORMATS</i></dt> 
<dd>Set the supported formats of the specified sink (identified by its numerical index) if supported by the sink. <i>FORMATS</i> is specified as a semi-colon (;) separated list of formats in the form 'encoding[, key1=value1, key2=value2, ...]' (for example, AC3 at 32000, 44100 and 48000 Hz would be specified as 'ac3-iec61937, format.rate = &quot;[ 32000, 44100, 48000 ]&quot;'). See https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/SupportedAudioFormats/ for possible encodings.</dd> 
<dt><b>send-message</b> <i>RECIPIENT</i> <i>MESSAGE</i> <i>MESSAGE_PARAMETERS</i></dt> 
<dd>Send a message to the specified recipient object. If applicable an additional string containing message parameters can be specified. A string is returned as a response to the message. For available messages see https://cgit.freedesktop.org/pulseaudio/pulseaudio/tree/doc/messaging_api.txt.</dd> 
<dt><b>subscribe</b></dt> 
<dd>Subscribe to events, pactl does not exit by itself, but keeps waiting for new events.</dd>
</dl> <h2>AUTHORS</h2>
<p>The PulseAudio Developers &lt;pulseaudio-discuss (at) lists (dot) freedesktop (dot) org&gt;; PulseAudio is available from <b>http://pulseaudio.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pulseaudio/">pulseaudio</a>(1)</b>, <b><a href="/docs/linux/man/1-pacmd/">pacmd</a>(1)</b></p>

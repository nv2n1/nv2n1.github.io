---
title: "ecasignalview(1)"
name: "ecasignalview"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecasignalview/"
description: "ecatools – audio processing utils based on ecasound"
---

<p>ecatools – audio processing utils based on ecasound</p> <h2>SYNOPSIS</h2>
<p>ecaconvert .extension file1 [ file2 ... fileN ]</p><p>ecafixdc file1 [ file2 ... fileN ]</p><p>ecalength file1 [ file2 ... fileN ]</p><p>ecamonitor [host][:port]</p><p>ecanormalize file1 [ file2 ... fileN ]</p><p>ecaplay [-dfhklopq] [ file1 file2 ... fileN ]</p><p>ecasignalview [ options ] [ input ] [ output ]</p><h2>DESCRIPTION</h2>
<p>Ecatools are simple command line utils for audio file processing. Each tool is designed to perform one specific operation. Most of the tools also support batch processing.</p>
<p><b>ECACONVERT</b></p>
<p>A tool for converting a set of files to a common target format. This target format is given as the first command line argument, and its syntax is <i>.ext</i>.</p>
<p><b>ECAFIXDC</b></p>
<p>A simple command-line tool for fixing DC-offset.</p>
<p><b>ECALENGTH</b></p>
<p>See the separate ecalength(1) man page.</p>
<p><b>ECAMONITOR</b></p>
<p>Ecamonitor is a util program that can be used to monitor an active ecasound session. Ecamonitor is able to show information about the current chainsetup such as list of inputs, outputs, current position, effects, the engine status and numerous other things.</p>
<p>By default ecamonitor will try to connect to IP4 address &quot;localhost&quot;, to port &quot;2868&quot;. A different address can be specified when starting ecamonitor, for example &quot;ecamonitor foo.mynetwork.com&quot; or &quot;ecamonitor foo.mynetwork.com:4500&quot;.</p>
<p>To enable inbound connections, ecasound has to be started with the <i>--daemon</i> option. Ecamonitor is implemented in Python using the NetECI API.</p>
<p><b>ECANORMALIZE</b></p>
<p>Ecanormalize is a command-line tool for normalizing audio files to utilize the full available sample resolution. Ecanormalize first finds out how much the input file can be amplified without clipping and if there is room for increase, a static gain will be applied to the file.</p>
<p><b>ECAPLAY</b></p>
<p>Ecaplay is a command-line tool for playing audio files. Ecaplay uses the libecasound engine and is thus able to handle all audio formats supported by the library.</p>
<p>Files can be selected for playback either by specifying the filenames on the command-line, or by using the playlist mechanism. In playlist mode, files can be added to the playlist using the <i>-q</i> option. The <i>-p</i> option can then be used to play all tracks on the playlist. Ecaplay will repeat the playlist tracks until explicitly stopped (with double Ctrl-C). Playlist can be flushed with <i>-f</i> and its contents listed with <i>-l</i> option.</p>
<p>If not otherwise specified, ecaplay will use the audio output device specified in <i>~/.ecasound/ecasoundrc</i> for playback. A different output device can be selected with <i>ECAPLAY_OUTPUT_DEVICE</i> shell environment variable or with the <i>-o:output_device</i> command-line option.</p>
<p>Playback can be stopped at any time with Ctrl-C. If multiple files are played, first Ctrl-C will stop the current file and move on to play the next one. Issuing Ctrl-C twice (within one second), will cause ecaplay to exit.</p>
<dl> 
<dt>-d:debuglevel</dt> 
<dd>Set libecasound debug level. See ecasound(1).</dd> 
<dt>-f</dt> 
<dd>Flush the playlist contents. See also options <i>-l, -p and -q</i>.</dd> 
<dt>-h</dt> 
<dd>Print usage information and exit.</dd> 
<dt>-k:number</dt> 
<dd>Skip ’number’ of files.</dd> 
<dt>-l</dt> 
<dd>List the current playlist contents to stdout. See also options <i>-f, -p and -q</i>.</dd> 
<dt>-o:output_device</dt> 
<dd>Use ’output_device’ instead of the default output device (as specified in <i>~/.ecasound/ecasoundrc</i>). Syntax is same as used by &quot;-o&quot; ecasound option (see ecasound(1) man page). This option overrides the <i>ECAPLAY_OUTPUT_DEVICE</i> environment variable (more info below).</dd> 
<dt>-p</dt> 
<dd>Play tracks in the playlist (in looped mode). See also options <i>-f, -l and -q</i>.</dd> 
<dt>-q</dt> 
<dd>Queue new tracks to the playlist. All filenames given on the command-line will be added to the the playlist. It is possible to queue new tracks while another instance of ecaplay is using the playlist. See also options <i>-f, -l</i> <i>and -p</i>.</dd> 
 
<dd><b>ECASIGNALVIEW</b></dd>
</dl>
<p>Ecasignalview is meant for monitoring signal amplitude and peak statistics. It accepts the following options:</p>
<dl> 
<dt>input</dt> 
<dd>The first option not starting with a ’-’ is interpreted as an input string. This can be a device or a filename. All formats supported by libecasound are accepted. Defaults to ’/dev/dsp’.</dd> 
<dt>output</dt> 
<dd>Similarly to input, second option not starting with a ’-’ is interpreted as output. Defaults to ’null’.</dd> 
<dt>-b:buffersize</dt> 
<dd>Buffersize in sample frames. Defaults to 128.</dd> 
<dt>-c</dt> 
<dd>Enable cumulative mode. Counters are not reset after refresh. <i>*deprecated*</i></dd> 
<dt>-d</dt> 
<dd>Enable debug mode.</dd> 
<dt>-f:format_string</dt> 
<dd>Specify default audio format. See ecasound(1) for details.</dd> 
<dt>-r:rate_msec</dt> 
<dd>Specify screen refresh rate in milliseconds.</dd> 
<dt>-I</dt> 
<dd>Use linear scale for showing audio sample amplitude.</dd> 
<dt>-L</dt> 
<dd>Use logarithmic scale for showing audio sample amplitude.</dd> 
<dt>-G, -B, -M*, -r, -z</dt> 
<dd>Ecasound options use to modify the engine behaviour, see ecasound(1) manpage for details.</dd> 
 
<dd>When ecasignalview is running, the following keyboard commands can be used to control the operation (requires system support for UNIX terminal interface control):</dd> 
<dt>spacebar</dt> 
<dd>Reset statistics (max-peak, avg-amplitude and clipped samples count).</dd> 
<dt>q or Q or Esc</dt> 
<dd>Quit ecasignalview.</dd> 
 
<dd>It is also possible to reset the max-peak and clipped-samples counters by sending a SIGHUP signal to the process (i.e. from another console: &quot;killall -v -HUP ecasignalview&quot;).</dd>
</dl>
<p>More complete documentation for ecasignalview can be found from &quot;Ecasound User’s Guide&quot; (see ’’http://nosignal.fi/ecasound -&gt; Documentation’’).</p> <h2>ENVIRONMENT</h2>
<p><i>ECASOUND</i> Path to the ecasound executable. Used by many ecatools.</p>
<p><i>ECAPLAY_OUTPUT_DEVICE</i> Device ecaplay should use for audio output. Same syntax as for ecaplay/ecasound &quot;-o&quot; option.</p> <h2>FILES</h2>
<p><i>~/.ecasound/ecasoundrc</i> The default ecasound resource file. See ecasoundrc(5) for details.</p>
<p><i>~/.ecasound/ecaplay_queue</i> File used to store the ecaplay playlist (one track per line with full path).</p> <h2>SEE ALSO</h2>
<p>ecasound (1), ecalength(1), &quot;HTML docs in the Documentation subdirectory&quot;</p> <h2>AUTHOR</h2>
<p>Kai Vehmanen, &lt;kvehmanen -at- eca -dot- cx &lt;kvehmanen -at- eca -dot- cx&gt;&gt;</p>

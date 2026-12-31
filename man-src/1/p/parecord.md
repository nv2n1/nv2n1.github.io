---

title: "parecord(1)"
name: "parecord"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parecord/"
description: "pacat – Play back or record raw or encoded audio streams on a PulseAudio sound server"
---

<p>pacat – Play back or record raw or encoded audio streams on a PulseAudio sound server</p> <h2>SYNOPSIS</h2>
<p>paplay [options] [FILE]</p><p>parecord [options] [FILE]</p><p>pacat [options] [FILE]</p><p>parec [options] [FILE]</p><p>pamon [options] [FILE]</p><p>pacat --help</p><p>pacat --version</p><h2>DESCRIPTION</h2>
<p><i>pacat</i> is a simple tool for playing back or capturing raw or encoded audio files on a PulseAudio sound server. It understands all audio file formats supported by <i>libsndfile</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-r | --record</b></dt> 
<dd>Capture audio data and write it to the specified file or to STDOUT if none is specified. If the tool is called under the name <i>parec</i> this is the default.</dd> 
<dt><b>-p | --playback</b></dt> 
<dd>Read audio data from the specified file or STDIN if none is specified, and play it back. If the tool is called under the name <i>pacat</i> this is the default.</dd> 
<dt><b>-v | --verbose</b></dt> 
<dd>Enable verbose operation. Dumps the current playback time to STDERR during playback/capturing.</dd> 
<dt><b>-s | --server</b><i>=SERVER</i></dt> 
<dd>Choose the server to connect to.</dd> 
<dt><b>-d | --device</b><i>=SINKORSOURCE</i></dt> 
<dd>Specify the symbolic name of the sink/source to play/record this stream on/from. The special names , and can be used to specify the default sink, source and monitor respectively.</dd> 
<dt><b>--monitor-stream</b><i>=INDEX</i></dt> 
<dd>Record from the sink input with index INDEX.</dd> 
<dt><b>-n | --client-name</b><i>=NAME</i></dt> 
<dd>Specify the client name <i>paplay</i> shall pass to the server when connecting.</dd> 
<dt><b>--stream-name</b><i>=NAME</i></dt> 
<dd>Specify the stream name <i>paplay</i> shall pass to the server when creating the stream.</dd> 
<dt><b>--volume</b><i>=VOLUME</i></dt> 
<dd>Specify the initial playback volume to use. Choose a value between 0 (silent) and 65536 (100% volume).</dd> 
<dt><b>--rate</b><i>=SAMPLERATE</i></dt> 
<dd>Capture or play back audio with the specified sample rate. Defaults to 44100 Hz.</dd> 
<dt><b>--format</b><i>=FORMAT</i></dt> 
<dd>Capture or play back audio with the specified sample format. See https://www.freedesktop.org/wiki/Software/PulseAudio/Documentation/User/SupportedAudioFormats/ for supported values. Defaults to s16ne.</dd> 
<dt><b>--channels</b><i>=CHANNELS</i></dt> 
<dd>Capture or play back audio with the specified number of channels. If more than two channels are used it is recommended to use the <b>--channel-map</b> option below. Defaults to 2.</dd> 
<dt><b>--channel-map</b><i>=CHANNELMAP</i></dt> 
<dd>Explicitly choose a channel map when playing back this stream. The argument should be a comma separated list of channel names: <b>front-left</b>, <b>front-right</b>, <b>mono</b>, <b>front-center</b>, <b>rear-left</b>, <b>rear-right</b>, <b>rear-center</b>, <b>lfe</b>, <b>front-left-of-center</b>, <b>front-right-of-center</b>, <b>side-left</b>, <b>side-right</b>, <b>top-center</b>, <b>top-front-center</b>, <b>top-front-left</b>, <b>top-front-right</b>, <b>top-rear-left</b>, <b>top-rear-right</b>, <b>top-rear-center</b>, or any of the 32 auxiliary channel names <b>aux0</b> to <b>aux31</b>.</dd> 
<dt><b>--fix-format</b></dt> 
<dd>If passed, the sample format of the stream is changed to the native format of the sink the stream is connected to.</dd> 
<dt><b>--fix-rate</b></dt> 
<dd>If passed, the sampling rate of the stream is changed to the native rate of the sink the stream is connected to.</dd> 
<dt><b>--fix-channels</b></dt> 
<dd>If passed, the number of channels and the channel map of the stream is changed to the native number of channels and the native channel map of the sink the stream is connected to.</dd> 
<dt><b>--no-remix</b></dt> 
<dd>Never upmix or downmix channels.</dd> 
<dt><b>--no-remap</b></dt> 
<dd>Never remap channels. Instead of mapping channels by their name this will match them solely by their index/order.</dd> 
<dt><b>--latency</b><i>=BYTES</i></dt> 
<dd>Explicitly configure the latency, with a time specified in bytes in the selected sample format. If left out the server will pick the latency, usually relatively high for power saving reasons. Use either this option or <b>--latency-msec</b>, but not both.</dd> 
<dt><b>--latency-msec</b><i>=MSEC</i></dt> 
<dd>Explicitly configure the latency, with a time specified in milliseconds. If left out the server will pick the latency, usually relatively high for power saving reasons. Use either this option or <b>--latency</b>, but not both.</dd> 
<dt><b>--process-time</b><i>=BYTES</i></dt> 
<dd>Explicitly configure the process time, with a time specified in bytes in the selected sample format. If left out the server will pick the process time. Use either this option or <b>--process-time-msec</b>, but not both.</dd> 
<dt><b>--process-time-msec</b><i>=MSEC</i></dt> 
<dd>Explicitly configure the process time, with a time specified in milliseconds. If left out the server will pick the process time. Use either this option or <b>--process-time</b>, but not both.</dd> 
<dt><b>--property</b><i>=PROPERTY=VALUE</i></dt> 
<dd>Attach a property to the client and stream. May be used multiple times</dd> 
<dt><b>--raw</b></dt> 
<dd>Play/record raw audio data. This is the default if this program is invoked as <i>pacat</i>, <i>parec</i> or <i>pamon</i>.</dd> 
<dt><b>--file-format</b><i>[=FFORMAT]</i></dt> 
<dd>Play/record encoded audio data in the file format specified. This is the default if this program is invoked as <i>paplay</i> and <i>parecord</i>.</dd> 
<dt><b>--list-file-formats</b></dt> 
<dd>List supported file formats.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Due to a limitation in <i>libsndfile</i> <i>paplay</i> currently does not always set the correct channel mapping for playback of multichannel (i.e. surround) audio files, even if the channel mapping information is available in the audio file.</p> <h2>AUTHORS</h2>
<p>The PulseAudio Developers &lt;pulseaudio-discuss (at) lists (dot) freedesktop (dot) org&gt;; PulseAudio is available from <b>http://pulseaudio.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pulseaudio/">pulseaudio</a>(1)</b>, <b><a href="/docs/linux/man/1-pactl/">pactl</a>(1)</b></p>

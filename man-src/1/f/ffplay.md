---

title: "ffplay(1)"
name: "ffplay"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffplay/"
description: "ffplay – FFplay media player"
---

<p>ffplay – FFplay media player</p> <h2>SYNOPSIS</h2>
<pre><code>ffplay [options] [input_url]</code></pre><h2>DESCRIPTION</h2>
<p>FFplay is a very simple and portable media player using the FFmpeg libraries and the SDL library. It is mostly used as a testbed for the various FFmpeg APIs.</p> <h2>OPTIONS</h2>
<p>All the numerical options, if not specified otherwise, accept a string representing a number as input, which may be followed by one of the SI unit prefixes, for example: 'K', 'M', or 'G'.</p>
<p>If 'i' is appended to the SI unit prefix, the complete prefix will be interpreted as a unit prefix for binary multiples, which are based on powers of 1024 instead of powers of 1000. Appending 'B' to the SI unit prefix multiplies the value by 8. This allows using, for example: 'KB', 'MiB', 'G' and 'B' as number suffixes.</p>
<p>Options which do not take arguments are boolean options, and set the corresponding value to true. They can be set to false by prefixing the option name with &quot;no&quot;. For example using &quot;-nofoo&quot; will set the boolean option with name &quot;foo&quot; to false.</p>
<p>Options that take arguments support a special syntax where the argument given on the command line is interpreted as a path to the file from which the actual argument value is loaded. To use this feature, add a forward slash '/' immediately before the option name (after the leading dash). E.g.</p>

<pre>        ffmpeg -i INPUT -/filter:v filter.script OUTPUT
</pre>
<p>will load a filtergraph description from the file named <i>filter.script</i>.</p> <h3>Stream specifiers</h3>
<p>Some options are applied per-stream, e.g. bitrate or codec. Stream specifiers are used to precisely specify which stream(s) a given option belongs to.</p>
<p>A stream specifier is a string generally appended to the option name and separated from it by a colon. E.g. &quot;-codec:a:1 ac3&quot; contains the &quot;a:1&quot; stream specifier, which matches the second audio stream. Therefore, it would select the ac3 codec for the second audio stream.</p>
<p>A stream specifier can match several streams, so that the option is applied to all of them. E.g. the stream specifier in &quot;-b:a 128k&quot; matches all audio streams.</p>
<p>An empty stream specifier matches all streams. For example, &quot;-codec copy&quot; or &quot;-codec: copy&quot; would copy all the streams without reencoding.</p>
<p>Possible forms of stream specifiers are:</p>
<dl> 
<dt><i>stream_index</i></dt> 
<dd>Matches the stream with this index. E.g. &quot;-threads:1 4&quot; would set the thread count for the second stream to 4. If <i>stream_index</i> is used as an additional stream specifier (see below), then it selects stream number <i>stream_index</i> from the matching streams. Stream numbering is based on the order of the streams as detected by libavformat except when a stream group specifier or program ID is also specified. In this case it is based on the ordering of the streams in the group or program.</dd> 
<dt><i>stream_type</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd><i>stream_type</i> is one of following: 'v' or 'V' for video, 'a' for audio, 's' for subtitle, 'd' for data, and 't' for attachments. 'v' matches all video streams, 'V' only matches video streams which are not attached pictures, video thumbnails or cover arts. If <i>additional_stream_specifier</i> is used, then it matches streams which both have this type and match the <i>additional_stream_specifier</i>. Otherwise, it matches all streams of the specified type.</dd> 
<dt><b>g:</b><i>group_specifier</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd>Matches streams which are in the group with the specifier <i>group_specifier</i>. if <i>additional_stream_specifier</i> is used, then it matches streams which both are part of the group and match the <i>additional_stream_specifier</i>. <i>group_specifier</i> may be one of the following:</dd>
</dl> <dl> 
<dt><i>group_index</i></dt> 
<dd>Match the stream with this group index.</dd> 
<dt><b>#</b><i>group_id</i> <b>or i:</b><i>group_id</i></dt> 
<dd>Match the stream with this group id.</dd>
</dl> 
<dl> 
<dt><b>p:</b><i>program_id</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd>Matches streams which are in the program with the id <i>program_id</i>. If <i>additional_stream_specifier</i> is used, then it matches streams which both are part of the program and match the <i>additional_stream_specifier</i>.</dd> 
<dt><b>#</b><i>stream_id</i> <b>or i:</b><i>stream_id</i></dt> 
<dd>Match the stream by stream id (e.g. PID in MPEG-TS container).</dd> 
<dt><b>m:</b><i>key</i><b>[:</b><i>value</i><b>]</b></dt> 
<dd>Matches streams with the metadata tag <i>key</i> having the specified value. If <i>value</i> is not given, matches streams that contain the given tag with any value. The colon character ':' in <i>key</i> or <i>value</i> needs to be backslash-escaped.</dd> 
<dt><b>disp:</b><i>dispositions</i><b>[:</b><i>additional_stream_specifier</i><b>]</b></dt> 
<dd>Matches streams with the given disposition(s). <i>dispositions</i> is a list of one or more dispositions (as printed by the <b>-dispositions</b> option) joined with '+'.</dd> 
<dt><b>u</b></dt> 
<dd>Matches streams with usable configuration, the codec must be defined and the essential information such as video dimension or audio sample rate must be present. <p>Note that in <b>ffmpeg</b>, matching by metadata will only work properly for input files.</p> </dd>
</dl> <h3>Generic options</h3>
<p>These options are shared amongst the ff* tools.</p>
<dl> 
<dt><b>-L, -license</b></dt> 
<dd>Show license.</dd> 
<dt><b>-h, -?, -help, --help [</b><i>arg</i><b>]</b></dt> 
<dd>Show help. An optional parameter may be specified to print help about a specific item. If no argument is specified, only basic (non advanced) tool options are shown. <p>Possible values of <i>arg</i> are:</p> </dd>
</dl> <dl> 
<dt><b>long</b></dt> 
<dd>Print advanced tool options in addition to the basic tool options.</dd> 
<dt><b>full</b></dt> 
<dd>Print complete list of options, including shared and private options for encoders, decoders, demuxers, muxers, filters, etc.</dd> 
<dt><b>decoder=</b><i>decoder_name</i></dt> 
<dd>Print detailed information about the decoder named <i>decoder_name</i>. Use the <b>-decoders</b> option to get a list of all decoders.</dd> 
<dt><b>encoder=</b><i>encoder_name</i></dt> 
<dd>Print detailed information about the encoder named <i>encoder_name</i>. Use the <b>-encoders</b> option to get a list of all encoders.</dd> 
<dt><b>demuxer=</b><i>demuxer_name</i></dt> 
<dd>Print detailed information about the demuxer named <i>demuxer_name</i>. Use the <b>-formats</b> option to get a list of all demuxers and muxers.</dd> 
<dt><b>muxer=</b><i>muxer_name</i></dt> 
<dd>Print detailed information about the muxer named <i>muxer_name</i>. Use the <b>-formats</b> option to get a list of all muxers and demuxers.</dd> 
<dt><b>filter=</b><i>filter_name</i></dt> 
<dd>Print detailed information about the filter named <i>filter_name</i>. Use the <b>-filters</b> option to get a list of all filters.</dd> 
<dt><b>bsf=</b><i>bitstream_filter_name</i></dt> 
<dd>Print detailed information about the bitstream filter named <i>bitstream_filter_name</i>. Use the <b>-bsfs</b> option to get a list of all bitstream filters.</dd> 
<dt><b>protocol=</b><i>protocol_name</i></dt> 
<dd>Print detailed information about the protocol named <i>protocol_name</i>. Use the <b>-protocols</b> option to get a list of all protocols.</dd>
</dl> 
<dl> 
<dt><b>-version</b></dt> 
<dd>Show version.</dd> 
<dt><b>-buildconf</b></dt> 
<dd>Show the build configuration, one option per line.</dd> 
<dt><b>-formats</b></dt> 
<dd>Show available formats (including devices).</dd> 
<dt><b>-demuxers</b></dt> 
<dd>Show available demuxers.</dd> 
<dt><b>-muxers</b></dt> 
<dd>Show available muxers.</dd> 
<dt><b>-devices</b></dt> 
<dd>Show available devices.</dd> 
<dt><b>-codecs</b></dt> 
<dd>Show all codecs known to libavcodec. <p>Note that the term 'codec' is used throughout this documentation as a shortcut for what is more correctly called a media bitstream format.</p> </dd> 
<dt><b>-decoders</b></dt> 
<dd>Show available decoders.</dd> 
<dt><b>-encoders</b></dt> 
<dd>Show all available encoders.</dd> 
<dt><b>-bsfs</b></dt> 
<dd>Show available bitstream filters.</dd> 
<dt><b>-protocols</b></dt> 
<dd>Show available protocols.</dd> 
<dt><b>-filters</b></dt> 
<dd>Show available libavfilter filters.</dd> 
<dt><b>-pix_fmts</b></dt> 
<dd>Show available pixel formats.</dd> 
<dt><b>-sample_fmts</b></dt> 
<dd>Show available sample formats.</dd> 
<dt><b>-layouts</b></dt> 
<dd>Show channel names and standard channel layouts.</dd> 
<dt><b>-dispositions</b></dt> 
<dd>Show stream dispositions.</dd> 
<dt><b>-colors</b></dt> 
<dd>Show recognized color names.</dd> 
<dt><b>-sources</b> <i>device</i><b>[,</b><i>opt1</i><b>=</b><i>val1</i><b>[,</b><i>opt2</i><b>=</b><i>val2</i><b>]...]</b></dt> 
<dd>Show autodetected sources of the input device. Some devices may provide system-dependent source names that cannot be autodetected. The returned list cannot be assumed to be always complete.  <pre>        ffmpeg -sources pulse,server=192.168.0.4
    </pre> </dd> 
<dt><b>-sinks</b> <i>device</i><b>[,</b><i>opt1</i><b>=</b><i>val1</i><b>[,</b><i>opt2</i><b>=</b><i>val2</i><b>]...]</b></dt> 
<dd>Show autodetected sinks of the output device. Some devices may provide system-dependent sink names that cannot be autodetected. The returned list cannot be assumed to be always complete.  <pre>        ffmpeg -sinks pulse,server=192.168.0.4
    </pre> </dd> 
<dt><b>-loglevel [</b><i>flags</i><b>+]</b><i>loglevel</i> <b>| -v [</b><i>flags</i><b>+]</b><i>loglevel</i></dt> 
<dd>Set logging level and flags used by the library. <p>The optional <i>flags</i> prefix can consist of the following values:</p> </dd>
</dl> <dl> 
<dt><b>repeat</b></dt> 
<dd>Indicates that repeated log output should not be compressed to the first line and the &quot;Last message repeated n times&quot; line will be omitted.</dd> 
<dt><b>level</b></dt> 
<dd>Indicates that log output should add a &quot;[level]&quot; prefix to each message line. This can be used as an alternative to log coloring, e.g. when dumping the log to file.</dd> 
<dt><b>time</b></dt> 
<dd>Indicates that log lines should be prefixed with time information.</dd> 
<dt><b>datetime</b></dt> 
<dd>Indicates that log lines should be prefixed with date and time information.</dd>
</dl> <p>Flags can also be used alone by adding a '+'/'-' prefix to set/reset a single flag without affecting other <i>flags</i> or changing <i>loglevel</i>. When setting both <i>flags</i> and <i>loglevel</i>, a '+' separator is expected between the last <i>flags</i> value and before <i>loglevel</i>.</p>
<p><i>loglevel</i> is a string or a number containing one of the following values:</p>
<dl> 
<dt><b>quiet, -8</b></dt> 
<dd>Show nothing at all; be silent.</dd> 
<dt><b>panic, 0</b></dt> 
<dd>Only show fatal errors which could lead the process to crash, such as an assertion failure. This is not currently used for anything.</dd> 
<dt><b>fatal, 8</b></dt> 
<dd>Only show fatal errors. These are errors after which the process absolutely cannot continue.</dd> 
<dt><b>error, 16</b></dt> 
<dd>Show all errors, including ones which can be recovered from.</dd> 
<dt><b>warning, 24</b></dt> 
<dd>Show all warnings and errors. Any message related to possibly incorrect or unexpected events will be shown.</dd> 
<dt><b>info, 32</b></dt> 
<dd>Show informative messages during processing. This is in addition to warnings and errors. This is the default value.</dd> 
<dt><b>verbose, 40</b></dt> 
<dd>Same as &quot;info&quot;, except more verbose.</dd> 
<dt><b>debug, 48</b></dt> 
<dd>Show everything, including debugging information.</dd> 
<dt><b>trace, 56</b></dt> 

</dl> <p>For example to enable repeated log output, add the &quot;level&quot; prefix, and set <i>loglevel</i> to &quot;verbose&quot;:</p>

<pre>        ffmpeg -loglevel repeat+level+verbose -i input output
</pre>
<p>Another example that enables repeated log output without affecting current state of &quot;level&quot; prefix flag or <i>loglevel</i>:</p>

<pre>        ffmpeg [...] -loglevel +repeat
</pre>
<p>By default the program logs to stderr. If coloring is supported by the terminal, colors are used to mark errors and warnings. Log coloring can be disabled setting the environment variable <b>AV_LOG_FORCE_NOCOLOR</b>, or can be forced setting the environment variable <b>AV_LOG_FORCE_COLOR</b>.</p> <dl> 
<dt><b>-report</b></dt> 
<dd>Dump full command line and log output to a file named &quot;<i>program</i>-<i>YYYYMMDD</i>-<i>HHMMSS</i>.log&quot; in the current directory. This file can be useful for bug reports. It also implies &quot;-loglevel debug&quot;. <p>Setting the environment variable <b>FFREPORT</b> to any value has the same effect. If the value is a ':'-separated key=value sequence, these options will affect the report; option values must be escaped if they contain special characters or the options delimiter ':' (see the ``Quoting and escaping'' section in the ffmpeg-utils manual).</p> <p>The following options are recognized:</p> </dd>
</dl> <dl> 
<dt><b>file</b></dt> 
<dd>set the file name to use for the report; %p is expanded to the name of the program, %t is expanded to a timestamp, &quot;%%&quot; is expanded to a plain &quot;%&quot;</dd> 
<dt><b>level</b></dt> 
<dd>set the log verbosity level using a numerical value (see &quot;-loglevel&quot;).</dd>
</dl> <p>For example, to output a report to a file named <i>ffreport.log</i> using a log level of 32 (alias for log level &quot;info&quot;):</p>

<pre>        FFREPORT=file=ffreport.log:level=32 ffmpeg -i input output
</pre>
<p>Errors in parsing the environment variable are not fatal, and will not appear in the report.</p> <dl> 
<dt><b>-hide_banner</b></dt> 
<dd>Suppress printing banner. <p>All FFmpeg tools will normally show a copyright notice, build options and library versions. This option can be used to suppress printing this information.</p> </dd> 
<dt><b>-cpuflags flags (</b><i>global</i><b>)</b></dt> 
<dd>Allows setting and clearing cpu flags. This option is intended for testing. Do not use it unless you know what you're doing.  <pre>        ffmpeg -cpuflags -sse+mmx ...
        ffmpeg -cpuflags mmx ...
        ffmpeg -cpuflags 0 ...
    </pre> <p>Possible flags for this option are:</p> </dd>
</dl> <dl> 
<dt><b>x86</b></dt> 

</dl> <dl> 
<dt><b>mmx</b></dt> 
 
<dt><b>mmxext</b></dt> 
 
<dt><b>sse</b></dt> 
 
<dt><b>sse2</b></dt> 
 
<dt><b>sse2slow</b></dt> 
 
<dt><b>sse3</b></dt> 
 
<dt><b>sse3slow</b></dt> 
 
<dt><b>ssse3</b></dt> 
 
<dt><b>atom</b></dt> 
 
<dt><b>sse4.1</b></dt> 
 
<dt><b>sse4.2</b></dt> 
 
<dt><b>avx</b></dt> 
 
<dt><b>avx2</b></dt> 
 
<dt><b>xop</b></dt> 
 
<dt><b>fma3</b></dt> 
 
<dt><b>fma4</b></dt> 
 
<dt><b>3dnow</b></dt> 
 
<dt><b>3dnowext</b></dt> 
 
<dt><b>bmi1</b></dt> 
 
<dt><b>bmi2</b></dt> 
 
<dt><b>cmov</b></dt> 

</dl> 
<dl> 
<dt><b>ARM</b></dt> 

</dl> <dl> 
<dt><b>armv5te</b></dt> 
 
<dt><b>armv6</b></dt> 
 
<dt><b>armv6t2</b></dt> 
 
<dt><b>vfp</b></dt> 
 
<dt><b>vfpv3</b></dt> 
 
<dt><b>neon</b></dt> 
 
<dt><b>setend</b></dt> 

</dl> 
<dl> 
<dt><b>AArch64</b></dt> 

</dl> <dl> 
<dt><b>armv8</b></dt> 
 
<dt><b>vfp</b></dt> 
 
<dt><b>neon</b></dt> 

</dl> 
<dl> 
<dt><b>PowerPC</b></dt> 

</dl> <dl> 
<dt><b>altivec</b></dt> 

</dl> 
<dl> 
<dt><b>Specific Processors</b></dt> 

</dl> <dl> 
<dt><b>pentium2</b></dt> 
 
<dt><b>pentium3</b></dt> 
 
<dt><b>pentium4</b></dt> 
 
<dt><b>k6</b></dt> 
 
<dt><b>k62</b></dt> 
 
<dt><b>athlon</b></dt> 
 
<dt><b>athlonxp</b></dt> 
 
<dt><b>k8</b></dt> 

</dl>  
<dl> 
<dt><b>-cpucount</b> <i>count</i> <b>(</b><i>global</i><b>)</b></dt> 
<dd>Override detection of CPU count. This option is intended for testing. Do not use it unless you know what you're doing.  <pre>        ffmpeg -cpucount 2
    </pre> </dd> 
<dt><b>-max_alloc</b> <i>bytes</i></dt> 
<dd>Set the maximum size limit for allocating a block on the heap by ffmpeg's family of malloc functions. Exercise <b>extreme caution</b> when using this option. Don't use if you do not understand the full consequence of doing so. Default is INT_MAX.</dd>
</dl> <h3>AVOptions</h3>
<p>These options are provided directly by the libavformat, libavdevice and libavcodec libraries. To see the list of available AVOptions, use the <b>-help</b> option. They are separated into two categories:</p>
<dl> 
<dt><b>generic</b></dt> 
<dd>These options can be set for any container, codec or device. Generic options are listed under AVFormatContext options for containers/devices and under AVCodecContext options for codecs.</dd> 
<dt><b>private</b></dt> 
<dd>These options are specific to the given container, device or codec. Private options are listed under their corresponding containers/devices/codecs.</dd>
</dl>
<p>For example to write an ID3v2.3 header instead of a default ID3v2.4 to an MP3 file, use the <b>id3v2_version</b> private option of the MP3 muxer:</p>

<pre>        ffmpeg -i input.flac -id3v2_version 3 out.mp3
</pre>
<p>All codec AVOptions are per-stream, and thus a stream specifier should be attached to them:</p>

<pre>        ffmpeg -i multichannel.mxf -map 0:v:0 -map 0:a:0 -map 0:a:0 -c:a:0 ac3 -b:a:0 640k -ac:a:1 2 -c:a:1 aac -b:2 128k out.mp4
</pre>
<p>In the above example, a multichannel audio stream is mapped twice for output. The first instance is encoded with codec ac3 and bitrate 640k. The second instance is downmixed to 2 channels and encoded with codec aac. A bitrate of 128k is specified for it using absolute index of the output stream.</p>
<p>Note: the <b>-nooption</b> syntax cannot be used for boolean AVOptions, use <b>-option 0</b>/<b>-option 1</b>.</p>
<p>Note: the old undocumented way of specifying per-stream AVOptions by prepending v/a/s to the options name is now obsolete and will be removed soon.</p> <h3>Main options</h3>
<dl> 
<dt><b>-x</b> <i>width</i></dt> 
<dd>Force displayed width.</dd> 
<dt><b>-y</b> <i>height</i></dt> 
<dd>Force displayed height.</dd> 
<dt><b>-fs</b></dt> 
<dd>Start in fullscreen mode.</dd> 
<dt><b>-an</b></dt> 
<dd>Disable audio.</dd> 
<dt><b>-vn</b></dt> 
<dd>Disable video.</dd> 
<dt><b>-sn</b></dt> 
<dd>Disable subtitles.</dd> 
<dt><b>-ss</b> <i>pos</i></dt> 
<dd>Seek to <i>pos</i>. Note that in most formats it is not possible to seek exactly, so <b>ffplay</b> will seek to the nearest seek point to <i>pos</i>. <p><i>pos</i> must be a time duration specification, see <b>the Time duration section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>.</p> </dd> 
<dt><b>-t</b> <i>duration</i></dt> 
<dd>Play <i>duration</i> seconds of audio/video. <p><i>duration</i> must be a time duration specification, see <b>the Time duration section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>.</p> </dd> 
<dt><b>-bytes</b></dt> 
<dd>Seek by bytes.</dd> 
<dt><b>-seek_interval</b></dt> 
<dd>Set custom interval, in seconds, for seeking using left/right keys. Default is 10 seconds.</dd> 
<dt><b>-nodisp</b></dt> 
<dd>Disable graphical display.</dd> 
<dt><b>-noborder</b></dt> 
<dd>Borderless window.</dd> 
<dt><b>-alwaysontop</b></dt> 
<dd>Window always on top. Available on: X11 with SDL &gt;= 2.0.5, Windows SDL &gt;= 2.0.6.</dd> 
<dt><b>-volume</b></dt> 
<dd>Set the startup volume. 0 means silence, 100 means no volume reduction or amplification. Negative values are treated as 0, values above 100 are treated as 100.</dd> 
<dt><b>-f</b> <i>fmt</i></dt> 
<dd>Force format.</dd> 
<dt><b>-window_title</b> <i>title</i></dt> 
<dd>Set window title (default is the input filename).</dd> 
<dt><b>-left</b> <i>title</i></dt> 
<dd>Set the x position for the left of the window (default is a centered window).</dd> 
<dt><b>-top</b> <i>title</i></dt> 
<dd>Set the y position for the top of the window (default is a centered window).</dd> 
<dt><b>-loop</b> <i>number</i></dt> 
<dd>Loops movie playback &lt;number&gt; times. 0 means forever.</dd> 
<dt><b>-showmode</b> <i>mode</i></dt> 
<dd>Set the show mode to use. Available values for <i>mode</i> are:</dd>
</dl> <dl> 
<dt><b>0, video</b></dt> 
<dd>show video</dd> 
<dt><b>1, waves</b></dt> 
<dd>show audio waves</dd> 
<dt><b>2, rdft</b></dt> 
<dd>show audio frequency band using RDFT ((Inverse) Real Discrete Fourier Transform)</dd>
</dl> <p>Default value is &quot;video&quot;, if video is not present or cannot be played &quot;rdft&quot; is automatically selected.</p>
<p>You can interactively cycle through the available show modes by pressing the key <b>w</b>.</p> <dl> 
<dt><b>-vf</b> <i>filtergraph</i></dt> 
<dd>Create the filtergraph specified by <i>filtergraph</i> and use it to filter the video stream. <p><i>filtergraph</i> is a description of the filtergraph to apply to the stream, and must have a single video input and a single video output. In the filtergraph, the input is associated to the label &quot;in&quot;, and the output to the label &quot;out&quot;. See the ffmpeg-filters manual for more information about the filtergraph syntax.</p> <p>You can specify this parameter multiple times and cycle through the specified filtergraphs along with the show modes by pressing the key <b>w</b>.</p> </dd> 
<dt><b>-af</b> <i>filtergraph</i></dt> 
<dd><i>filtergraph</i> is a description of the filtergraph to apply to the input audio. Use the option &quot;-filters&quot; to show all the available filters (including sources and sinks).</dd> 
<dt><b>-i</b> <i>input_url</i></dt> 
<dd>Read <i>input_url</i>.</dd>
</dl> <h3>Advanced options</h3>
<dl> 
<dt><b>-stats</b></dt> 
<dd>Print several playback statistics, in particular show the stream duration, the codec parameters, the current position in the stream and the audio/video synchronisation drift. It is shown by default, unless the log level is lower than &quot;info&quot;. Its display can be forced by manually specifying this option. To disable it, you need to specify &quot;-nostats&quot;.</dd> 
<dt><b>-fast</b></dt> 
<dd>Non-spec-compliant optimizations.</dd> 
<dt><b>-genpts</b></dt> 
<dd>Generate pts.</dd> 
<dt><b>-sync</b> <i>type</i></dt> 
<dd>Set the master clock to audio (&quot;type=audio&quot;), video (&quot;type=video&quot;) or external (&quot;type=ext&quot;). Default is audio. The master clock is used to control audio-video synchronization. Most media players use audio as master clock, but in some cases (streaming or high quality broadcast) it is necessary to change that. This option is mainly used for debugging purposes.</dd> 
<dt><b>-ast</b> <i>audio_stream_specifier</i></dt> 
<dd>Select the desired audio stream using the given stream specifier. The stream specifiers are described in the <b>Stream specifiers</b> chapter. If this option is not specified, the &quot;best&quot; audio stream is selected in the program of the already selected video stream.</dd> 
<dt><b>-vst</b> <i>video_stream_specifier</i></dt> 
<dd>Select the desired video stream using the given stream specifier. The stream specifiers are described in the <b>Stream specifiers</b> chapter. If this option is not specified, the &quot;best&quot; video stream is selected.</dd> 
<dt><b>-sst</b> <i>subtitle_stream_specifier</i></dt> 
<dd>Select the desired subtitle stream using the given stream specifier. The stream specifiers are described in the <b>Stream specifiers</b> chapter. If this option is not specified, the &quot;best&quot; subtitle stream is selected in the program of the already selected video or audio stream.</dd> 
<dt><b>-autoexit</b></dt> 
<dd>Exit when video is done playing.</dd> 
<dt><b>-exitonkeydown</b></dt> 
<dd>Exit if any key is pressed.</dd> 
<dt><b>-exitonmousedown</b></dt> 
<dd>Exit if any mouse button is pressed.</dd> 
<dt><b>-codec:</b><i>media_specifier</i><b> </b><i>codec_name</i></dt> 
<dd>Force a specific decoder implementation for the stream identified by <i>media_specifier</i>, which can assume the values &quot;a&quot; (audio), &quot;v&quot; (video), and &quot;s&quot; subtitle.</dd> 
<dt><b>-acodec</b> <i>codec_name</i></dt> 
<dd>Force a specific audio decoder.</dd> 
<dt><b>-vcodec</b> <i>codec_name</i></dt> 
<dd>Force a specific video decoder.</dd> 
<dt><b>-scodec</b> <i>codec_name</i></dt> 
<dd>Force a specific subtitle decoder.</dd> 
<dt><b>-autorotate</b></dt> 
<dd>Automatically rotate the video according to file metadata. Enabled by default, use <b>-noautorotate</b> to disable it.</dd> 
<dt><b>-framedrop</b></dt> 
<dd>Drop video frames if video is out of sync. Enabled by default if the master clock is not set to video. Use this option to enable frame dropping for all master clock sources, use <b>-noframedrop</b> to disable it.</dd> 
<dt><b>-infbuf</b></dt> 
<dd>Do not limit the input buffer size, read as much data as possible from the input as soon as possible. Enabled by default for realtime streams, where data may be dropped if not read in time. Use this option to enable infinite buffers for all inputs, use <b>-noinfbuf</b> to disable it.</dd> 
<dt><b>-filter_threads</b> <i>nb_threads</i></dt> 
<dd>Defines how many threads are used to process a filter pipeline. Each pipeline will produce a thread pool with this many threads available for parallel processing. The default is 0 which means that the thread count will be determined by the number of available CPUs.</dd> 
<dt><b>-enable_vulkan</b></dt> 
<dd>Use vulkan renderer rather than SDL builtin renderer. Depends on libplacebo.</dd> 
<dt><b>-vulkan_params</b></dt> 
<dd>Vulkan configuration using a list of <i>key</i>=<i>value</i> pairs separated by &quot;:&quot;.</dd> 
<dt><b>-hwaccel</b></dt> 
<dd>Use HW accelerated decoding. Enable this option will enable vulkan renderer automatically.</dd> 
<dt><b>-video_bg</b> <i>pattern</i></dt> 
<dd>Set the video background pattern used for transparent videos. For solid color patterns you can use the color name or color code as specified in the <b>Color section in the <a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a>(1) manual</b>. You can also use the special &quot;tiles&quot; keyword for a checker board style pattern. This is also the default. The &quot;none&quot; pattern does rendering without alpha blending effectively ignoring alpha channel.</dd>
</dl> <h3>While playing</h3>
<dl> 
<dt><b>q, ESC</b></dt> 
<dd>Quit.</dd> 
<dt><b>f</b></dt> 
<dd>Toggle full screen.</dd> 
<dt><b>p, SPC</b></dt> 
<dd>Pause.</dd> 
<dt><b>m</b></dt> 
<dd>Toggle mute.</dd> 
<dt><b>9, 0</b></dt> 
 
<dt><b>/, *</b></dt> 
<dd>Decrease and increase volume respectively.</dd> 
<dt><b>a</b></dt> 
<dd>Cycle audio channel in the current program.</dd> 
<dt><b>v</b></dt> 
<dd>Cycle video channel.</dd> 
<dt><b>t</b></dt> 
<dd>Cycle subtitle channel in the current program.</dd> 
<dt><b>c</b></dt> 
<dd>Cycle program.</dd> 
<dt><b>w</b></dt> 
<dd>Cycle video filters or show modes.</dd> 
<dt><b>s</b></dt> 
<dd>Step to the next frame. <p>Pause if the stream is not already paused, step to the next video frame, and pause.</p> </dd> 
<dt><b>left/right</b></dt> 
<dd>Seek backward/forward by 10 seconds or a custom interval if -seek_interval is set.</dd> 
<dt><b>down/up</b></dt> 
<dd>Seek backward/forward 1 minute.</dd> 
<dt><b>page down/page up</b></dt> 
<dd>Seek to previous/next chapter or backward/forward 10 minutes if no chapters.</dd> 
<dt><b>right mouse click</b></dt> 
<dd>Seek to percentage in file corresponding to fraction of width.</dd> 
<dt><b>left mouse double-click</b></dt> 
<dd>Toggle full screen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffplay-all/">ffplay-all</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffprobe/">ffprobe</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-scaler/">ffmpeg-scaler</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-resampler/">ffmpeg-resampler</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-codecs/">ffmpeg-codecs</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-bitstream-filters/">ffmpeg-bitstream-filters</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-formats/">ffmpeg-formats</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-devices/">ffmpeg-devices</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-protocols/">ffmpeg-protocols</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-filters/">ffmpeg-filters</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>

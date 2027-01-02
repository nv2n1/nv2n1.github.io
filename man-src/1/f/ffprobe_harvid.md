---
title: "ffprobe_harvid(1)"
name: "ffprobe_harvid"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffprobe_harvid/"
description: "ffprobe – ffprobe media prober"
---

<p>ffprobe – ffprobe media prober</p> <h2>SYNOPSIS</h2>
<pre><code>ffprobe [options] input_url</code></pre><h2>DESCRIPTION</h2>
<p>ffprobe gathers information from multimedia streams and prints it in human- and machine-readable fashion.</p>
<p>For example it can be used to check the format of the container used by a multimedia stream and the format and type of each media stream contained in it.</p>
<p>If a url is specified in input, ffprobe will try to open and probe the url content. If the url cannot be opened or recognized as a multimedia file, a positive exit code is returned.</p>
<p>If no output is specified as output with <b>o</b> ffprobe will write to stdout.</p>
<p>ffprobe may be employed both as a standalone application or in combination with a textual filter, which may perform more sophisticated processing, e.g. statistical processing or plotting.</p>
<p>Options are used to list some of the formats supported by ffprobe or for specifying which information to display, and for setting how ffprobe will show it.</p>
<p>ffprobe output is designed to be easily parsable by a textual filter, and consists of one or more sections of a form defined by the selected writer, which is specified by the <b>output_format</b> option.</p>
<p>Sections may contain other nested sections, and are identified by a name (which may be shared by other sections), and an unique name. See the output of <b>sections</b>.</p>
<p>Metadata tags stored in the container or in the streams are recognized and printed in the corresponding &quot;FORMAT&quot;, &quot;STREAM&quot;, &quot;STREAM_GROUP_STREAM&quot; or &quot;PROGRAM_STREAM&quot; section.</p> <h2>OPTIONS</h2>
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
<dt><b>-f</b> <i>format</i></dt> 
<dd>Force format to use.</dd> 
<dt><b>-unit</b></dt> 
<dd>Show the unit of the displayed values.</dd> 
<dt><b>-prefix</b></dt> 
<dd>Use SI prefixes for the displayed values. Unless the &quot;-byte_binary_prefix&quot; option is used all the prefixes are decimal.</dd> 
<dt><b>-byte_binary_prefix</b></dt> 
<dd>Force the use of binary prefixes for byte values.</dd> 
<dt><b>-sexagesimal</b></dt> 
<dd>Use sexagesimal format HH:MM:SS.MICROSECONDS for time values.</dd> 
<dt><b>-pretty</b></dt> 
<dd>Prettify the format of the displayed values, it corresponds to the options &quot;-unit -prefix -byte_binary_prefix -sexagesimal&quot;.</dd> 
<dt><b>-output_format, -of, -print_format</b> <i>writer_name</i><b>[=</b><i>writer_options</i><b>]</b></dt> 
<dd>Set the output printing format. <p><i>writer_name</i> specifies the name of the writer, and <i>writer_options</i> specifies the options to be passed to the writer.</p> <p>For example for printing the output in JSON format, specify:</p>  <pre>        -output_format json
    </pre> <p>For more details on the available output printing formats, see the Writers section below.</p> </dd> 
<dt><b>-sections</b></dt> 
<dd>Print sections structure and section information, and exit. The output is not meant to be parsed by a machine.</dd> 
<dt><b>-select_streams</b> <i>stream_specifier</i></dt> 
<dd>Select only the streams specified by <i>stream_specifier</i>. This option affects only the options related to streams (e.g. &quot;show_streams&quot;, &quot;show_packets&quot;, etc.). <p>For example to show only audio streams, you can use the command:</p>  <pre>        ffprobe -show_streams -select_streams a INPUT
    </pre> <p>To show only video packets belonging to the video stream with index 1:</p>  <pre>        ffprobe -show_packets -select_streams v:1 INPUT
    </pre> </dd> 
<dt><b>-show_data</b></dt> 
<dd>Show payload data, as a hexadecimal and ASCII dump (other formats can be selected using <b>-data_dump_format</b>). Coupled with <b>-show_packets</b>, it will dump the packets' data. Coupled with <b>-show_streams</b>, it will dump the codec extradata. <p>The dump is printed as the &quot;data&quot; field. It may contain newlines.</p> </dd> 
<dt><b>-show_data_hash</b> <i>algorithm</i></dt> 
<dd>Show a hash of payload data, for packets with <b>-show_packets</b> and for codec extradata with <b>-show_streams</b>.</dd> 
<dt><b>-data_dump_format</b> <i>format</i></dt> 
<dd>Select a format used for the data dumps enabled with the <b>-show_data</b> option. The default is &quot;xxd&quot; which is a hexdump format compatible with the well-known <b>xxd</b> program. &quot;base64&quot; is also supported.</dd> 
<dt><b>-show_error</b></dt> 
<dd>Show information about the error found when trying to probe the input. <p>The error information is printed within a section with name &quot;ERROR&quot;.</p> </dd> 
<dt><b>-show_format</b></dt> 
<dd>Show information about the container format of the input multimedia stream. <p>All the container format information is printed within a section with name &quot;FORMAT&quot;.</p> </dd> 
<dt><b>-show_entries</b> <i>section_entries</i></dt> 
<dd>Set list of entries to show. <p>Entries are specified according to the following syntax. <i>section_entries</i> contains a list of section entries separated by &quot;:&quot;. Each section entry is composed by a section name (or unique name), optionally followed by a list of entries local to that section, separated by &quot;,&quot;.</p> <p>If section name is specified but is followed by no &quot;=&quot;, all entries are printed to output, together with all the contained sections. Otherwise only the entries specified in the local section entries list are printed. In particular, if &quot;=&quot; is specified but the list of local entries is empty, then no entries will be shown for that section.</p> <p>Note that the order of specification of the local section entries is not honored in the output, and the usual display order will be retained.</p> <p>The formal syntax is given by:</p>  <pre>        &lt;LOCAL_SECTION_ENTRIES&gt; ::= &lt;SECTION_ENTRY_NAME&gt;[,&lt;LOCAL_SECTION_ENTRIES&gt;]
        &lt;SECTION_ENTRY&gt;         ::= &lt;SECTION_NAME&gt;[=[&lt;LOCAL_SECTION_ENTRIES&gt;]]
        &lt;SECTION_ENTRIES&gt;       ::= &lt;SECTION_ENTRY&gt;[:&lt;SECTION_ENTRIES&gt;]
    </pre> <p>For example, to show only the index and type of each stream, and the PTS time, duration time, and stream index of the packets, you can specify the argument:</p>  <pre>        packet=pts_time,duration_time,stream_index : stream=index,codec_type
    </pre> <p>To show all the entries in the section &quot;format&quot;, but only the codec type in the section &quot;stream&quot;, specify the argument:</p>  <pre>        format : stream=codec_type
    </pre> <p>To show all the tags in the stream and format sections:</p>  <pre>        stream_tags : format_tags
    </pre> <p>To show only the &quot;title&quot; tag (if available) in the stream sections:</p>  <pre>        stream_tags=title
    </pre> </dd> 
<dt><b>-show_packets</b></dt> 
<dd>Show information about each packet contained in the input multimedia stream. <p>The information for each single packet is printed within a dedicated section with name &quot;PACKET&quot;.</p> </dd> 
<dt><b>-show_frames</b></dt> 
<dd>Show information about each frame and subtitle contained in the input multimedia stream. <p>The information for each single frame is printed within a dedicated section with name &quot;FRAME&quot; or &quot;SUBTITLE&quot;.</p> </dd> 
<dt><b>-show_log</b> <i>loglevel</i></dt> 
<dd>Show logging information from the decoder about each frame according to the value set in <i>loglevel</i>, (see &quot;-loglevel&quot;). This option requires &quot;-show_frames&quot;. <p>The information for each log message is printed within a dedicated section with name &quot;LOG&quot;.</p> </dd> 
<dt><b>-show_streams</b></dt> 
<dd>Show information about each media stream contained in the input multimedia stream. <p>Each media stream information is printed within a dedicated section with name &quot;STREAM&quot;.</p> </dd> 
<dt><b>-show_programs</b></dt> 
<dd>Show information about programs and their streams contained in the input multimedia stream. <p>Each media stream information is printed within a dedicated section with name &quot;PROGRAM_STREAM&quot;.</p> </dd> 
<dt><b>-show_stream_groups</b></dt> 
<dd>Show information about stream groups and their streams contained in the input multimedia stream. <p>Each media stream information is printed within a dedicated section with name &quot;STREAM_GROUP_STREAM&quot;.</p> </dd> 
<dt><b>-show_chapters</b></dt> 
<dd>Show information about chapters stored in the format. <p>Each chapter is printed within a dedicated section with name &quot;CHAPTER&quot;.</p> </dd> 
<dt><b>-count_frames</b></dt> 
<dd>Count the number of frames per stream and report it in the corresponding stream section.</dd> 
<dt><b>-count_packets</b></dt> 
<dd>Count the number of packets per stream and report it in the corresponding stream section.</dd> 
<dt><b>-read_intervals</b> <i>read_intervals</i></dt> 
<dd>Read only the specified intervals. <i>read_intervals</i> must be a sequence of interval specifications separated by &quot;,&quot;. <b>ffprobe</b> will seek to the interval starting point, and will continue reading from that. <p>Each interval is specified by two optional parts, separated by &quot;%&quot;.</p> <p>The first part specifies the interval start position. It is interpreted as an absolute position, or as a relative offset from the current position if it is preceded by the &quot;+&quot; character. If this first part is not specified, no seeking will be performed when reading this interval.</p> <p>The second part specifies the interval end position. It is interpreted as an absolute position, or as a relative offset from the current position if it is preceded by the &quot;+&quot; character. If the offset specification starts with &quot;#&quot;, it is interpreted as the number of packets to read (not including the flushing packets) from the interval start. If no second part is specified, the program will read until the end of the input.</p> <p>Note that seeking is not accurate, thus the actual interval start point may be different from the specified position. Also, when an interval duration is specified, the absolute end time will be computed by adding the duration to the interval start point found by seeking the file, rather than to the specified start value.</p> <p>The formal syntax is given by:</p>  <pre>        &lt;INTERVAL&gt;  ::= [&lt;START&gt;|+&lt;START_OFFSET&gt;][%[&lt;END&gt;|+&lt;END_OFFSET&gt;]]
        &lt;INTERVALS&gt; ::= &lt;INTERVAL&gt;[,&lt;INTERVALS&gt;]
    </pre> <p>A few examples follow.</p> </dd>
</dl> <ul> <li>Seek to time 10, read packets until 20 seconds after the found seek point, then seek to position &quot;01:30&quot; (1 minute and thirty seconds) and read packets until position &quot;01:45&quot;.  <pre>        10%+20,01:30%01:45
    </pre> </li> <li>Read only 42 packets after seeking to position &quot;01:23&quot;:  <pre>        01:23%+#42
    </pre> </li> <li>Read only the first 20 seconds from the start:  <pre>        %+20
    </pre> </li> <li>Read from the start until position &quot;02:30&quot;:  <pre>        %02:30
    </pre> </li>
</ul> 
<dl> 
<dt><b>-show_private_data, -private</b></dt> 
<dd>Show private data, that is data depending on the format of the particular shown element. This option is enabled by default, but you may need to disable it for specific uses, for example when creating XSD-compliant XML output.</dd> 
<dt><b>-show_program_version</b></dt> 
<dd>Show information related to program version. <p>Version information is printed within a section with name &quot;PROGRAM_VERSION&quot;.</p> </dd> 
<dt><b>-show_library_versions</b></dt> 
<dd>Show information related to library versions. <p>Version information for each library is printed within a section with name &quot;LIBRARY_VERSION&quot;.</p> </dd> 
<dt><b>-show_versions</b></dt> 
<dd>Show information related to program and library versions. This is the equivalent of setting both <b>-show_program_version</b> and <b>-show_library_versions</b> options.</dd> 
<dt><b>-show_pixel_formats</b></dt> 
<dd>Show information about all pixel formats supported by FFmpeg. <p>Pixel format information for each format is printed within a section with name &quot;PIXEL_FORMAT&quot;.</p> </dd> 
<dt><b>-show_optional_fields</b> <i>value</i></dt> 
<dd>Some writers viz. JSON and XML, omit the printing of fields with invalid or non-applicable values, while other writers always print them. This option enables one to control this behaviour. Valid values are &quot;always&quot;/1, &quot;never&quot;/0 and &quot;auto&quot;/-1. Default is <i>auto</i>.</dd> 
<dt><b>-analyze_frames</b></dt> 
<dd>Analyze frames and/or their side data up to the provided read interval, providing additional information that may be useful at a stream level. Must be paired with the <b>-show_streams</b> option or it will have no effect. <p>Currently, the additional fields provided by this option when enabled are the &quot;closed_captions&quot; and &quot;film_grain&quot; fields.</p> <p>For example, to analyze the first 20 seconds and populate these fields:</p>  <pre>        ffprobe -show_streams -analyze_frames -read_intervals &quot;%+20&quot; INPUT
    </pre> </dd> 
<dt><b>-bitexact</b></dt> 
<dd>Force bitexact output, useful to produce output which is not dependent on the specific build.</dd> 
<dt><b>-i</b> <i>input_url</i></dt> 
<dd>Read <i>input_url</i>.</dd> 
<dt><b>-o</b> <i>output_url</i></dt> 
<dd>Write output to <i>output_url</i>. If not specified, the output is sent to stdout.</dd> 
<dt><b>-c:</b><i>media_specifier</i><b> </b><i>codec_name</i></dt> 
 
<dt><b>-codec:</b><i>media_specifier</i><b> </b><i>codec_name</i></dt> 
<dd>Force a specific decoder implementation for the stream identified by <i>media_specifier</i>, which can assume the values &quot;a&quot; (audio), &quot;v&quot; (video), &quot;s&quot; (subtitle), and &quot;d&quot; (data).</dd>
</dl> <h2>WRITERS</h2>
<p>A writer defines the output format adopted by <b>ffprobe</b>, and will be used for printing all the parts of the output.</p>
<p>A writer may accept one or more arguments, which specify the options to adopt. The options are specified as a list of <i>key</i>=<i>value</i> pairs, separated by &quot;:&quot;.</p>
<p>All writers support the following options:</p>
<dl> 
<dt><b>string_validation, sv</b></dt> 
<dd>Set string validation mode. <p>The following values are accepted.</p> </dd>
</dl> <dl> 
<dt><b>fail</b></dt> 
<dd>The writer will fail immediately in case an invalid string (UTF-8) sequence or code point is found in the input. This is especially useful to validate input metadata.</dd> 
<dt><b>ignore</b></dt> 
<dd>Any validation error will be ignored. This will result in possibly broken output, especially with the json or xml writer.</dd> 
<dt><b>replace</b></dt> 
<dd>The writer will substitute invalid UTF-8 sequences or code points with the string specified with the <b>string_validation_replacement</b>.</dd>
</dl> <p>Default value is <b>replace</b>.</p> <dl> 
<dt><b>string_validation_replacement, svr</b></dt> 
<dd>Set replacement string to use in case <b>string_validation</b> is set to <b>replace</b>. <p>In case the option is not specified, the writer will assume the empty string, that is it will remove the invalid sequences from the input strings.</p> </dd>
</dl>
<p>A description of the currently available writers follows.</p> <h3>default</h3>
<p>Default format.</p>
<p>Print each section in the form:</p>

<pre>        [SECTION]
        key1=val1
        ...
        keyN=valN
        [/SECTION]
</pre>
<p>Metadata tags are printed as a line in the corresponding FORMAT, STREAM, STREAM_GROUP_STREAM or PROGRAM_STREAM section, and are prefixed by the string &quot;TAG:&quot;.</p>
<p>A description of the accepted options follows.</p>
<dl> 
<dt><b>nokey, nk</b></dt> 
<dd>If set to 1 specify not to print the key of each field. Default value is 0.</dd> 
<dt><b>noprint_wrappers, nw</b></dt> 
<dd>If set to 1 specify not to print the section header and footer. Default value is 0.</dd>
</dl> <h3>compact, csv</h3>
<p>Compact and CSV format.</p>
<p>The &quot;csv&quot; writer is equivalent to &quot;compact&quot;, but supports different defaults.</p>
<p>Each section is printed on a single line. If no option is specified, the output has the form:</p>

<pre>        section|key1=val1| ... |keyN=valN
</pre>
<p>Metadata tags are printed in the corresponding &quot;format&quot; or &quot;stream&quot; section. A metadata tag key, if printed, is prefixed by the string &quot;tag:&quot;.</p>
<p>The description of the accepted options follows.</p>
<dl> 
<dt><b>item_sep, s</b></dt> 
<dd>Specify the character to use for separating fields in the output line. It must be a single printable character, it is &quot;|&quot; by default (&quot;,&quot; for the &quot;csv&quot; writer).</dd> 
<dt><b>nokey, nk</b></dt> 
<dd>If set to 1 specify not to print the key of each field. Its default value is 0 (1 for the &quot;csv&quot; writer).</dd> 
<dt><b>escape, e</b></dt> 
<dd>Set the escape mode to use, default to &quot;c&quot; (&quot;csv&quot; for the &quot;csv&quot; writer). <p>It can assume one of the following values:</p> </dd>
</dl> <dl> 
<dt><b>c</b></dt> 
<dd>Perform C-like escaping. Strings containing a newline (<b>\n</b>), carriage return (<b>\r</b>), a tab (<b>\t</b>), a form feed (<b>\f</b>), the escaping character (<b>\</b>) or the item separator character <i>SEP</i> are escaped using C-like fashioned escaping, so that a newline is converted to the sequence <b>\n</b>, a carriage return to <b>\r</b>, <b>\</b> to <b>\\</b> and the separator <i>SEP</i> is converted to <b>\</b><i>SEP</i>.</dd> 
<dt><b>csv</b></dt> 
<dd>Perform CSV-like escaping, as described in RFC4180. Strings containing a newline (<b>\n</b>), a carriage return (<b>\r</b>), a double quote (<b>&quot;</b>), or <i>SEP</i> are enclosed in double-quotes.</dd> 
<dt><b>none</b></dt> 
<dd>Perform no escaping.</dd>
</dl> 
<dl> 
<dt><b>print_section, p</b></dt> 
<dd>Print the section name at the beginning of each line if the value is 1, disable it with value set to 0. Default value is 1.</dd>
</dl> <h3>flat</h3>
<p>Flat format.</p>
<p>A free-form output where each line contains an explicit key=value, such as &quot;streams.stream.3.tags.foo=bar&quot;. The output is shell escaped, so it can be directly embedded in sh scripts as long as the separator character is an alphanumeric character or an underscore (see <i>sep_char</i> option).</p>
<p>The description of the accepted options follows.</p>
<dl> 
<dt><b>sep_char, s</b></dt> 
<dd>Separator character used to separate the chapter, the section name, IDs and potential tags in the printed field key. <p>Default value is <b>.</b>.</p> </dd> 
<dt><b>hierarchical, h</b></dt> 
<dd>Specify if the section name specification should be hierarchical. If set to 1, and if there is more than one section in the current chapter, the section name will be prefixed by the name of the chapter. A value of 0 will disable this behavior. <p>Default value is 1.</p> </dd>
</dl> <h3>ini</h3>
<p>INI format output.</p>
<p>Print output in an INI based format.</p>
<p>The following conventions are adopted:</p>
<ul> <li>all key and values are UTF-8</li> <li><b>.</b> is the subgroup separator</li> <li>newline, <b>\t</b>, <b>\f</b>, <b>\b</b> and the following characters are escaped</li> <li><b>\</b> is the escape character</li> <li><b>#</b> is the comment indicator</li> <li><b>=</b> is the key/value separator</li> <li><b>:</b> is not used but usually parsed as key/value separator</li>
</ul>
<p>This writer accepts options as a list of <i>key</i>=<i>value</i> pairs, separated by <b>:</b>.</p>
<p>The description of the accepted options follows.</p>
<dl> 
<dt><b>hierarchical, h</b></dt> 
<dd>Specify if the section name specification should be hierarchical. If set to 1, and if there is more than one section in the current chapter, the section name will be prefixed by the name of the chapter. A value of 0 will disable this behavior. <p>Default value is 1.</p> </dd>
</dl> <h3>json</h3>
<p>JSON based format.</p>
<p>Each section is printed using JSON notation.</p>
<p>The description of the accepted options follows.</p>
<dl> 
<dt><b>compact, c</b></dt> 
<dd>If set to 1 enable compact output, that is each section will be printed on a single line. Default value is 0.</dd>
</dl>
<p>For more information about JSON, see &lt;<b>http://www.json.org/</b>&gt;.</p> <h3>xml</h3>
<p>XML based format.</p>
<p>The XML output is described in the XML schema description file <i>ffprobe.xsd</i> installed in the FFmpeg datadir.</p>
<p>An updated version of the schema can be retrieved at the url &lt;<b>http://www.ffmpeg.org/schema/ffprobe.xsd</b>&gt;, which redirects to the latest schema committed into the FFmpeg development source code tree.</p>
<p>Note that the output issued will be compliant to the <i>ffprobe.xsd</i> schema only when no special global output options (<b>unit</b>, <b>prefix</b>, <b>byte_binary_prefix</b>, <b>sexagesimal</b> etc.) are specified.</p>
<p>The description of the accepted options follows.</p>
<dl> 
<dt><b>fully_qualified, q</b></dt> 
<dd>If set to 1 specify if the output should be fully qualified. Default value is 0. This is required for generating an XML file which can be validated through an XSD file.</dd> 
<dt><b>xsd_strict, x</b></dt> 
<dd>If set to 1 perform more checks for ensuring that the output is XSD compliant. Default value is 0. This option automatically sets <b>fully_qualified</b> to 1.</dd>
</dl>
<p>For more information about the XML format, see &lt;<b>https://www.w3.org/XML/</b>&gt;.</p> <h2>TIMECODE</h2>
<p><b>ffprobe</b> supports Timecode extraction:</p>
<ul> <li>MPEG1/2 timecode is extracted from the GOP, and is available in the video stream details (<b>-show_streams</b>, see <i>timecode</i>).</li> <li>MOV timecode is extracted from tmcd track, so is available in the tmcd stream metadata (<b>-show_streams</b>, see <i>TAG:timecode</i>).</li> <li>DV, GXF and AVI timecodes are available in format metadata (<b>-show_format</b>, see <i>TAG:timecode</i>).</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ffprobe-all/">ffprobe-all</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg/">ffmpeg</a></b>(1), <b><a href="/docs/linux/man/1-ffplay/">ffplay</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-utils/">ffmpeg-utils</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-scaler/">ffmpeg-scaler</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-resampler/">ffmpeg-resampler</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-codecs/">ffmpeg-codecs</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-bitstream-filters/">ffmpeg-bitstream-filters</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-formats/">ffmpeg-formats</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-devices/">ffmpeg-devices</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-protocols/">ffmpeg-protocols</a></b>(1), <b><a href="/docs/linux/man/1-ffmpeg-filters/">ffmpeg-filters</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The FFmpeg developers.</p>
<p>For details about the authorship, see the Git history of the project (https://git.ffmpeg.org/ffmpeg), e.g. by typing the command <b>git log</b> in the FFmpeg source directory, or browsing the online repository at &lt;<b>https://git.ffmpeg.org/ffmpeg</b>&gt;.</p>
<p>Maintainers for the specific components are listed in the file <i>MAINTAINERS</i> in the source code tree.</p>

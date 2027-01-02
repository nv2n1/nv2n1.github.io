---
title: "darkice.cfg(5)"
name: "darkice-cfg"
section: "5"
letter: "d"
url: "/docs/linux/man/5-darkice-cfg/"
description: "darkice.cfg – configuration file for darkice"
---

<p>darkice.cfg – configuration file for darkice</p> <h2>DESCRIPTION</h2>
<p>The configuration file consists of sections, with key = value pairs separated with spaces and/or tabs inside each section:</p>

<pre>[section1]
# this is a whole line comment
key = value
an ugly key name = long value    # this end is a comment too
[section2]
# this is a whole line comment in section 2
key = value
an ugly key name = long value    # this end is a comment too</pre>
<p>A proper <b>DarkIce</b> configuration file contains the following sections:</p>
<pre>[general]
[input]
[icecast-0] ... [icecast-7]
[icecast2-0] ... [icecast2-7]
[shoutcast-0] ... [shoutcast-7]
[file-0] ... [file-7]</pre>
<p>The order of the sections is not important. Sections [general] and [input] are required, and at least one of [icecast-x], [icecast2-x], [shoutcast-x] or [file-x] is needed.</p>
<p>In particular, the following sections and values are recognized:</p>
<p><b>[general]</b></p>
<p>This section describes general operational parameters (required).</p>
<p>Required values:</p>

<dl> 
<dt><i>duration</i></dt> 
<dd>Time for DarkIce to run, in seconds. If 0, run forever.</dd> 
<dt><i>bufferSecs</i></dt> 
<dd>Data read from the sound card is buffered before sent to the encoder. Each buffer will be able to hold this many seconds of samples.  </dd>
</dl>
<p>Optional values:</p>

<dl> 
<dt><i>reconnect</i></dt> 
<dd>Try to reconnect to the server(s) if the connection is broken during streaming, &quot;yes&quot; or &quot;no&quot;. (optional parameter, defaults to &quot;yes&quot;)</dd> 
<dt><i>realtime</i></dt> 
<dd>Use POSIX realtime scheduling, &quot;yes&quot; or &quot;no&quot;. (optional parameter, defaults to &quot;yes&quot;)</dd> 
<dt><i>rtprio</i></dt> 
<dd>Scheduling priority for the realtime threads. (optional parameter, defaults to 4)   </dd>
</dl>
<p><b>[input]</b></p>
<p>This section describes the input (required).</p>
<p>Required values:</p>

<dl> 
<dt><i>device</i></dt> 
<dd>Specify the device to record from, which can be an OSS DSP device, an ALSA source, PulseAudio source or you can use Jack audio. - OSS DSP audio device to record from (e.g. /dev/dsp) - ALSA DSP device name (e.g. hwplug:0,0) - for PulseAudio use &quot;pulseaudio&quot; - the string 'jack', to have an unconnected Jack port, or <br/> 'jack_auto' to automatically make Jack connect to the first source.</dd> 
<dt><i>sampleRate</i></dt> 
<dd>The sample rate to record with, samples per second (e.g. 44100 for 44.1kHz CD-quality audio, 22050 for 22kHz or 11025 for 11kHz)</dd> 
<dt><i>bitsPerSample</i></dt> 
<dd>Number of bits to use for each sample (e.g. 8 bits or 16 bits)</dd> 
<dt><i>channel</i></dt> 
<dd>Number of channels to record (e.g. 1 for mono, 2 for stereo)</dd> 
<dt><i>jackClientName</i></dt> 
<dd>The name of the jack input channel created by darkice if device=jack is specified.</dd> 
<dt><i>paSourceName</i></dt> 
<dd>The name of the PulseAudio source to use. It can be &quot;default&quot;, an index or a device string obtained from running &quot;pactl list&quot;  </dd>
</dl>
<p><b>[icecast-x]</b></p>
<p>This section describes an output to an <b>IceCast 1.3.x</b> server or <b>Darwin Streaming Server</b> , while encoding with a lame encoder. There may be at most 8 outputs, numbered from 0 ... 7. The number is included in the section name (e.g. [icecast-0] ... [icecast-7]). The stream will be reachable at <i>http://&lt;server&gt;:&lt;port&gt;/&lt;mountPoint&gt;</i></p>
<p>Required values:</p>

<dl> 
<dt><i>bitrateMode</i></dt> 
<dd>The bit rate mode of the encoding, either &quot;cbr&quot;, &quot;abr&quot; or &quot;vbr&quot;, standing for constant bit rate, average bit rate and variable bit respectively. Use the bitrate and/or quality values to specify details of the appropriate bit rate mode.</dd> 
<dt><i>bitrate</i></dt> 
<dd>Bit rate to encode to in kBits / sec (e.g. 96). Only used when cbr or abr bit rate modes are specified.</dd> 
<dt><i>quality</i></dt> 
<dd>The quality of encoding a value between 0.0 .. 1.0 (e.g. 0.8), with 1.0 being the highest quality. Use a value greater than 0.0. Only used when cbr or vbr bit rate modes are specified.</dd> 
<dt><i>server</i></dt> 
<dd>The <b>IceCast</b> server's name (e.g. yp.yourserver.com)</dd> 
<dt><i>port</i></dt> 
<dd>The port to connect to the IceCast server (e.g. 8000)</dd> 
<dt><i>password</i></dt> 
<dd>The password to use to connect to the <b>IceCast</b> server</dd> 
<dt><i>mountPoint</i></dt> 
<dd>Mount point for the stream on the server  </dd>
</dl>
<p>Optional values:</p>

<dl> 
<dt><i>sampleRate</i></dt> 
<dd>The sample rate of the encoded mp3 output. If not specified, defaults to the value of the input sample rate.</dd> 
<dt><i>channel</i></dt> 
<dd>Number of channels for the mp3 output (e.g. 1 for mono, 2 for stereo). If not specified, defaults to the value of the input sample rate.</dd> 
<dt><i>name</i></dt> 
<dd>Name of the stream</dd> 
<dt><i>description</i></dt> 
<dd>Description of the stream</dd> 
<dt><i>url</i></dt> 
<dd>Url related to the stream</dd> 
<dt><i>genre</i></dt> 
<dd>Genre of the stream</dd> 
<dt><i>public</i></dt> 
<dd>&quot;yes&quot; or &quot;no&quot;, whether the stream is public</dd> 
<dt><i>remoteDumpFile</i></dt> 
<dd>The file the <b>IceCast</b> server should dump the contents of this stream on its side.</dd> 
<dt><i>localDumpFile</i></dt> 
<dd>Dump the same mp3 data sent to the <b>IceCast</b> server to this local file.</dd> 
<dt><i>fileAddDate</i></dt> 
<dd>&quot;yes&quot; or &quot;no&quot; if you want to automatically insert a date string in the localDumpFile name before its extension or at the end of file name if no extension present</dd> 
<dt><i>fileDateFormat</i></dt> 
<dd>The date format to use for appending the date to the dump file name. Defaults to &quot;[%m-%d-%Y-%H-%M-%S]&quot;. All format strings acceptable by strftime() can be used, see the strftime man page for details. Only applicable is fileAddDate is &quot;true&quot;.</dd> 
<dt><i>lowpass</i></dt> 
<dd>Lowpass filter setting for the lame encoder, in Hz. Frequencies above the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled.</dd> 
<dt><i>highpass</i></dt> 
<dd>Highpass filter setting for the lame encoder, in Hz. Frequencies below the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled.</dd> 
<dt><i>compression</i></dt> 
<dd>Compression level of the FLAC encoder. An integer value between 0 (fast, least compression) and 8 (slow, most compression). If not set, the encoder's default value (5) is used.  </dd>
</dl>
<p><b>[icecast2-x]</b></p>
<p>This section describes an output to an <b>IceCast2</b> server, while encoding with the ogg vobis encoder. There may be at most 8 outputs, numbered from 0 ... 7. The number is included in the section name (e.g. [icecast2-0] ... [icecast2-7]). The stream will be reachable at <i>http://&lt;server&gt;:&lt;port&gt;/&lt;mountPoint&gt;</i></p>
<p><b>DarkIce</b> supports both fixed bitrate and variable bitrate vorbis streams. When using fixed bitrate, specify the bitrate using the <i>bitrate</i> field. When using variable bitrate, specify the quality of the stream by the <i>quality</i> field, which is a value between 0.0 and 1.0.</p>
<p>Required values:</p>

<dl> 
<dt><i>format</i></dt> 
<dd>Format of the stream sent to the <b>IceCast2</b> server. Supported formats are 'vorbis', 'opus', 'flac', 'mp3', 'mp2', 'aac' and 'aacp'.</dd> 
<dt><i>bitrateMode</i></dt> 
<dd>The bit rate mode of the encoding, either &quot;cbr&quot;, &quot;abr&quot; or &quot;vbr&quot;, standing for constant bit rate, average bit rate and variable bit respectively. Use the bitrate and/or quality values to specify details of the appropriate bit rate mode. Ogg Opus only supports 'cbr' and 'abr'.</dd> 
<dt><i>bitrate</i></dt> 
<dd>Bit rate to encode to in kBits / sec (e.g. 96). Only used when cbr or abr bit rate modes are specified.</dd> 
<dt><i>quality</i></dt> 
<dd>The quality of encoding a value between 0.0 .. 1.0 (e.g. 0.8), with 1.0 being the highest quality. Use a value greater than 0.0. Only used when vbr bit rate mode is specified for Ogg Vorbis format, or in vbr and abr modes for mp3 and mp2 format.</dd> 
<dt><i>server</i></dt> 
<dd>The <b>IceCast2</b> server's name (e.g. yp.yourserver.com)</dd> 
<dt><i>port</i></dt> 
<dd>The port to connect to the IceCast server (e.g. 8000)</dd> 
<dt><i>password</i></dt> 
<dd>The password to use to connect to the <b>IceCast2</b> server</dd> 
<dt><i>mountPoint</i></dt> 
<dd>Mount point for the stream on the server  </dd>
</dl>
<p>Optional values:</p>

<dl> 
<dt><i>sampleRate</i></dt> 
<dd>The sample rate of the encoded output. If not specified, defaults to the value of the input sample rate. Please note that Ogg Opus only supports 48kHz sample rate, and will resample to this rate.</dd> 
<dt><i>channel</i></dt> 
<dd>Number of channels for the output (e.g. 1 for mono, 2 for stereo). If not specified, defaults to the value of the input sample rate. Different channels for input and output are only supported for mp3, but not for Ogg Vorbis.</dd> 
<dt><i>maxBitrate</i></dt> 
<dd>The maximum bitrate of the stream. Only used when in cbr mode and in Ogg Vorbis format.</dd> 
<dt><i>name</i></dt> 
<dd>Name of the stream</dd> 
<dt><i>description</i></dt> 
<dd>Description of the stream</dd> 
<dt><i>url</i></dt> 
<dd>Url related to the stream</dd> 
<dt><i>genre</i></dt> 
<dd>Genre of the stream</dd> 
<dt><i>public</i></dt> 
<dd>&quot;yes&quot; or &quot;no&quot;, whether the stream is public</dd> 
<dt><i>localDumpFile</i></dt> 
<dd>Dump the same Ogg Vorbis data sent to the <b>IceCast2</b> server to this local file.</dd> 
<dt><i>fileAddDate</i></dt> 
<dd>&quot;yes&quot; or &quot;no&quot; if you want to automatically insert a date string in the localDumpFile name before its extension or at the end of file name if no extension present</dd> 
<dt><i>fileDateFormat</i></dt> 
<dd>The date format to use for appending the date to the dump file name. Defaults to &quot;[%m-%d-%Y-%H-%M-%S]&quot;. All format strings acceptable by strftime() can be used, see the strftime man page for details. Only applicable is fileAddDate is &quot;true&quot;.</dd> 
<dt><i>lowpass</i></dt> 
<dd>Lowpass filter setting for the lame encoder, in Hz. Frequencies above the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled. Only has effect if the mp3 or mp2 format is used.</dd> 
<dt><i>highpass</i></dt> 
<dd>Highpass filter setting for the lame encoder, in Hz. Frequencies below the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled. Only has effect if the mp3 or mp2 format is used.  </dd>
</dl>
<p><b>[shoutcast-x]</b></p>
<p>This section describes an output to a <b>ShoutCast</b> server, while encoding with a lame encoder. There may be at most 8 outputs, numbered from 0 ... 7. The number is included in the section name (e.g. [shoutcast-0] ... [shoutcast-7]). The stream will be reachable at <i>http://&lt;server&gt;:&lt;port-1&gt;/</i></p>
<p>Required values:</p>

<dl> 
<dt><i>bitrateMode</i></dt> 
<dd>The bit rate mode of the encoding, either &quot;cbr&quot;, &quot;abr&quot; or &quot;vbr&quot;, standing for constant bit rate, average bit rate and variable bit respectively. Use the bitrate and/or quality values to specify details of the appropriate bit rate mode.</dd> 
<dt><i>bitrate</i></dt> 
<dd>Bit rate to encode to in kBits / sec (e.g. 96). Only used when cbr or abr bit rate modes are specified.</dd> 
<dt><i>quality</i></dt> 
<dd>The quality of encoding a value between 0.0 .. 1.0 (e.g. 0.8), with 1.0 being the highest quality. Use a value greater than 0.0. Only used when cbr or vbr bit rate modes are specified.</dd> 
<dt><i>server</i></dt> 
<dd>The <b>ShoutCast</b> server's name (e.g. yp.yourserver.com)</dd> 
<dt><i>port</i></dt> 
<dd>The source port to connect to the ShoutCast server (e.g. 8001)</dd> 
<dt><i>password</i></dt> 
<dd>The password to use to connect to the <b>ShoutCast</b> server  </dd>
</dl>
<p>Optional values:</p>

<dl> 
<dt><i>mountPoint</i></dt> 
<dd>Mount point for the stream on the server. Only works on Darwin Streaming Server, the original Shoutcast server does not support mount points</dd> 
<dt><i>sampleRate</i></dt> 
<dd>The sample rate of the encoded mp3 output. If not specified, defaults to the value of the input sample rate.</dd> 
<dt><i>channel</i></dt> 
<dd>Number of channels for the mp3 output (e.g. 1 for mono, 2 for stereo). If not specified, defaults to the value of the input sample rate.</dd> 
<dt><i>name</i></dt> 
<dd>Name of the stream</dd> 
<dt><i>url</i></dt> 
<dd>Url related to the stream</dd> 
<dt><i>genre</i></dt> 
<dd>Genre of the stream</dd> 
<dt><i>public</i></dt> 
<dd>&quot;yes&quot; or &quot;no&quot;, whether the stream is public</dd> 
<dt><i>irc</i></dt> 
<dd>IRC information related to the stream</dd> 
<dt><i>aim</i></dt> 
<dd>AIM information related to the stream</dd> 
<dt><i>icq</i></dt> 
<dd>ICQ information related to the stream</dd> 
<dt><i>lowpass</i></dt> 
<dd>Lowpass filter setting for the lame encoder, in Hz. Frequencies above the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled.</dd> 
<dt><i>highpass</i></dt> 
<dd>Highpass filter setting for the lame encoder, in Hz. Frequencies below the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled.</dd> 
<dt><i>localDumpFile</i></dt> 
<dd>Dump the same mp3 data sent to the <b>ShoutCast</b> server to this local file.</dd> 
<dt><i>fileAddDate</i></dt> 
<dd>&quot;yes&quot; or &quot;no&quot; if you want to automatically insert a date string in the localDumpFile name before its extension or at the end of file name if no extension present</dd> 
<dt><i>fileDateFormat</i></dt> 
<dd>The date format to use for appending the date to the dump file name. Defaults to &quot;[%m-%d-%Y-%H-%M-%S]&quot;. All format strings acceptable by strftime() can be used, see the strftime man page for details. Only applicable is fileAddDate is &quot;true&quot;.</dd>
</dl>
<p><b>[file-x]</b></p>
<p>This section describes an output to a local file in either Ogg Vorbis or mp3 format. There may be at most 8 outputs, numbered from 0 ... 7. The number is included in the section name (e.g. [file-0] ... [file-7]).</p>
<p>Required values:</p>

<dl> 
<dt><i>format</i></dt> 
<dd>Format to encode in. Must be either 'mp3', 'mp2', 'vorbis', 'opus', 'aac' or 'aacp'.</dd> 
<dt><i>bitrateMode</i></dt> 
<dd>The bit rate mode of the encoding, either &quot;cbr&quot;, &quot;abr&quot; or &quot;vbr&quot;, standing for constant bit rate, average bit rate and variable bit respectively. Use the bitrate and/or quality values to specify details of the appropriate bit rate mode.</dd> 
<dt><i>bitrate</i></dt> 
<dd>Bit rate to encode to in kBits / sec (e.g. 96). Only used when cbr or abr bit rate modes are specified.</dd> 
<dt><i>quality</i></dt> 
<dd>The quality of encoding a value between 0.0 .. 1.0 (e.g. 0.8), with 1.0 being the highest quality. Use a value greater than 0.0. Only used when cbr or vbr bit rate modes are specified.</dd> 
<dt><i>fileName</i></dt> 
<dd>The name of the local file to save the encoded data into.  </dd>
</dl>
<p>Optional values:</p>

<dl> 
<dt><i>sampleRate</i></dt> 
<dd>The sample rate of the encoded mp3 output. If not specified, defaults to the value of the input sample rate. Only used if the output format is mp3.</dd> 
<dt><i>lowpass</i></dt> 
<dd>Lowpass filter setting for the lame encoder, in Hz. Frequencies above the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled. Only used if the output format is mp3.</dd> 
<dt><i>highpass</i></dt> 
<dd>Highpass filter setting for the lame encoder, in Hz. Frequencies below the specified value will be cut. If not set or set to 0, the encoder's default behaviour is used. If set to -1, the filter is disabled. Only used if the output format is mp3.  </dd>
</dl>
<p>A sample configuration file follows. This file makes <b>DarkIce</b> stream for 1 minute (60 seconds) from the audio device <i>/dev/dsp</i> at 22.05kHz, 16 bit stereo. It will build up a connection to the <b>IceCast</b> server yp.yourserver.com on port 8000 with the password &quot;hackme&quot;. The stream will be encoded to 96 kb/s mp3 with quality 0.8, and will be reachable at <i>http://yp.yourserver.com:8000/live96</i> to mp3 players. The encoding session will be stored by <b>IceCast</b> in the file <i>/tmp/server-dump.mp3</i> on the server side, and also by <b>DarkIce</b> in the file <i>/tmp/encoder-dump.mp3</i> on the encoder side.</p>

<pre>[general]
duration        = 60
bufferSecs      = 5
[input]
device          = /dev/dsp
sampleRate      = 22050
bitsPerSample   = 16
channel         = 2
[icecast-0]
bitrateMode     = cbr
bitrate         = 96
quality         = 0.8
server          = yp.yourserver.com
port            = 8000
password        = hackme
mountPoint      = live96
name            = DarkIce trial
description     = This is only a trial
url             = http://www.yourserver.com
genre           = live
public          = no
remoteDumpFile  = /tmp/server-dump.mp3
localDumpFile   = /tmp/encoder-dump.mp3
fileAddDate     = no</pre>

<p>The following sample configuration file simply encodes the 16 bit stereo 44.1 kHz sound card input into Ogg Vorbis at average bit rate 96 kb/s for 60 seconds, and saves it in the local file at /tmp/save.ogg.</p>

<pre>[general]
duration        = 60
bufferSecs      = 5
[input]
device          = /dev/dsp
sampleRate      = 44100
bitsPerSample   = 16
channel         = 2
[file-0]
format          = vorbis
bitrateMode     = abr
bitrate         = 96
fileName        = /tmp/save.ogg</pre>

<p>A bit more complicated sample follows. This one makes <b>DarkIce</b> stream for 1 hour (3600 seconds) from the audio device <i>/dev/dsp</i> at 44.1kHz, 16 bit stereo.</p>
<p>It will build up a connection to an <b>IceCast</b> server yp.your-ice-server.com on port 8000 with the password &quot;ice-hackme&quot;. The sound for this stream will be cut at 10500 Hz from above. The stream will be encoded to average bit rate 96 kb/s mp3 and resampled to 22.05kHz and 1 channel (mono). The stream will be reachable at <i>http://yp.your-ice-server.com:8000/live96</i> to mp3 players. The encoding session will be stored by <b>IceCast</b> in the file <i>/tmp/live96.mp3</i> on the server side.</p>
<p>It will also connect to a <i>ShoutCast</i> server at yp.your-shout-server.com on port 8001 with the password &quot;shout-hackme&quot; This stream will be encoded to constant bit rate 128 kb/s mp3 with quality 0.8, and will be reachable at <i>http://yp.your-shout-server.com:8000</i> to mp3 players.</p>

<pre>[general]
duration        = 3600
bufferSecs      = 5
[input]
device          = /dev/dsp
sampleRate      = 22050
bitsPerSample   = 16
channel         = 2
[icecast-0]
sampleRate      = 22050
channel         = 1
bitrateMode     = abr
bitrate         = 96
lowpass         = 10500
server          = yp.your-ice-server.com
port            = 8000
password        = ice-hackme
mountPoint      = live96
name            = DarkIce trial
description     = This is only a trial
url             = http://www.yourserver.com
genre           = live
public          = yes
remoteDumpFile  = /tmp/live96.mp3
[shoutcast-0]
bitrateMode     = cbr
bitrate         = 128
quality         = 0.8
server          = yp.your-shout-server.com
port            = 8001
password        = shout-hackme
name            = DarkIce trial
url             = http://www.yourserver.com
genre           = live
public          = yes
irc             = irc.yourserver.com
aim             = aim here
icq             = I see you too</pre>

 <h2>BUGS</h2>
<p>Lots of bugs.</p>

 <h2>SEE ALSO</h2>
<p>darkice(1)</p>

 <h2>AUTHOR</h2>
<p>Akos Maroy <i>&lt;darkeye@tyrell.hu&gt;</i></p>

 <h2>LINKS</h2>
<p>Project homepage: <i>http://darkice.org/</i></p>
<p><b>IceCast</b> homepage: <i>http://www.icecast.org/</i></p>
<p><b>ShoutCast</b> homepage: <i>http://www.shoutcast.com/</i></p>
<p><b>Lame</b> homepage: <i>http://www.mp3dev.org/mp3/</i></p>
<p><b>Ogg Vorbis</b> homepage: <i>http://www.xiph.org/ogg/vorbis/</i></p>
<p><b>Ogg Opus</b> homepage: <i>http://www.opus-codec.org/</i></p>

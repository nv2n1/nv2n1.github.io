---
title: "roc-send(1)"
name: "roc-send"
section: "1"
letter: "r"
url: "/docs/linux/man/1-roc-send/"
description: "roc-send – send real-time audio"
---

<p>roc-send – send real-time audio</p> <h2>SYNOPSIS</h2>
<pre><code>roc-send OPTIONS</code></pre><h2>DESCRIPTION</h2>
<p>Read audio stream from an audio device or file and send it to remote receiver.</p> <h3>Options</h3> <dl> 
<dt><b>-h<i>,</i><b> --help</b></b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-v<b>,</b><b> --verbose</b></b></dt> 
<dd>Increase verbosity level (may be used multiple times)</dd> 
<dt><b>-L<b>,</b><b> --list-supported</b></b></dt> 
<dd>list supported schemes and formats</dd> 
<dt><b>-i<b>,</b><b></b></b><i><b>--input</b><b>=</b></i><b><b>IO_URI</b></b></dt> 
<dd>Input file or device URI</dd> 
<dt><b>--input-format<b>=</b></b><i><b>FILE_FORMAT</b></i></dt> 
<dd>Force input file format</dd> 
<dt><b>-s<b>,</b><b></b></b><i><b>--source</b><b>=</b></i><b><b>ENDPOINT_URI</b></b></dt> 
<dd>Remote source endpoint</dd> 
<dt><b>-r<b>,</b><b></b></b><i><b>--repair</b><b>=</b></i><b><b>ENDPOINT_URI</b></b></dt> 
<dd>Remote repair endpoint</dd> 
<dt><b>-c<b>,</b><b></b></b><i><b>--control</b><b>=</b></i><b><b>ENDPOINT_URI</b></b></dt> 
<dd>Remote control endpoint</dd> 
<dt><b>--reuseaddr</b></dt> 
<dd>enable SO_REUSEADDR when binding sockets</dd> 
<dt><b>--target-latency<b>=</b></b><i><b>STRING</b></i></dt> 
<dd>Target latency, TIME units</dd> 
<dt><b>--io-latency<b>=</b></b><i><b>STRING</b></i></dt> 
<dd>Recording target latency, TIME units</dd> 
<dt><b>--latency-tolerance<b>=</b></b><i><b>STRING</b></i></dt> 
<dd>Maximum deviation from target latency, TIME units</dd> 
<dt><b>--nbsrc<b>=</b></b><i><b>INT</b></i></dt> 
<dd>Number of source packets in FEC block</dd> 
<dt><b>--nbrpr<b>=</b></b><i><b>INT</b></i></dt> 
<dd>Number of repair packets in FEC block</dd> 
<dt><b>--packet-len<b>=</b></b><i><b>STRING</b></i></dt> 
<dd>Outgoing packet length, TIME units</dd> 
<dt><b>--frame-len<b>=</b></b><i><b>TIME</b></i></dt> 
<dd>Duration of the internal frames, TIME units</dd> 
<dt><b>--max-packet-size<b>=</b></b><i><b>SIZE</b></i></dt> 
<dd>Maximum packet size, in SIZE units</dd> 
<dt><b>--max-frame-size<b>=</b></b><i><b>SIZE</b></i></dt> 
<dd>Maximum internal frame size, in SIZE units</dd> 
<dt><b>--rate<b>=</b></b><i><b>INT</b></i></dt> 
<dd>Override input sample rate, Hz</dd> 
<dt><b>--latency-backend<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Which latency to use in latency tuner (possible values=&quot;niq&quot; default=`niq')</dd> 
<dt><b>--latency-profile<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Latency tuning profile (possible values=&quot;responsive&quot;, &quot;gradual&quot;, &quot;intact&quot; default=`intact')</dd> 
<dt><b>--resampler-backend<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Resampler backend (possible values=&quot;default&quot;, &quot;builtin&quot;, &quot;speex&quot;, &quot;speexdec&quot; default=`default')</dd> 
<dt><b>--resampler-profile<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Resampler profile (possible values=&quot;low&quot;, &quot;medium&quot;, &quot;high&quot; default=`medium')</dd> 
<dt><b>--interleaving</b></dt> 
<dd>Enable packet interleaving (default=off)</dd> 
<dt><b>--profiling</b></dt> 
<dd>Enable self profiling (default=off)</dd> 
<dt><b>--color<b>=</b></b><i><b>ENUM</b></i></dt> 
<dd>Set colored logging mode for stderr output (possible values=&quot;auto&quot;, &quot;always&quot;, &quot;never&quot; default=`auto')</dd>
</dl><h3>Endpoint URI</h3>
<p><b>--source</b>, <b>--repair</b>, and <b>--control</b> options define network endpoints to which to send the traffic.</p>
<p><i>ENDPOINT_URI</i> should have the following form:</p>
<p><b>protocol://host[:port][/path][?query]</b></p>
<p>Examples:</p> <ul> <li><b>rtsp://localhost:123/path?query</b></li> <li><b>rtp+rs8m://localhost:123</b></li> <li><b>rtp://127.0.0.1:123</b></li> <li><b>rtp://[::1]:123</b></li> <li><b>rtcp://10.9.8.3:123</b></li>
</ul><p>The list of supported protocols can be retrieved using <b>--list-supported</b> option.</p>
<p>The host field should be either FQDN (domain name), or IPv4 address, or IPv6 address in square brackets.</p>
<p>The port field can be omitted if the protocol defines standard port. Otherwise, it is mandatory.</p>
<p>The path and query fields are allowed only for protocols that support them, e.g. for RTSP.</p>
<p>If FEC is enabled, a pair of a source and repair endpoints should be provided. The two endpoints should use compatible protocols, e.g. <b>rtp+rs8m://</b> for source endpoint, and <b>rs8m://</b> for repair endpoint. If FEC is disabled, a single source endpoint should be provided.</p>
<p>Supported source and repair protocols:</p> <ul> <li>source <b>rtp://</b>, repair none (bare RTP without FEC)</li> <li>source <b>rtp+rs8m://</b>, repair <b>rs8m://</b> (RTP with Reed-Solomon FEC)</li> <li>source <b>rtp+ldpc://</b>, repair <b>ldpc://</b> (RTP with LDPC-Staircase FEC)</li>
</ul><p>In addition, it is recommended to provide control endpoint. It is used to exchange non-media information used to identify session, carry feedback, etc. If no control endpoint is provided, session operates in reduced fallback mode, which may be less robust and may not support all features.</p>
<p>Supported control protocols:</p> <dl> 
<dt>•</dt> 
<dd><b>rtcp://</b></dd>
</dl><h3>IO URI</h3>
<p><b>--input</b> option requires a device or file URI in one of the following forms:</p> <ul> <li><b>DEVICE_TYPE://DEVICE_NAME</b> -- audio device</li> <li><b>DEVICE_TYPE://default</b> -- default audio device for given device type</li> <li><b>file:///ABS/PATH</b> -- absolute file path</li> <li><b>file://localhost/ABS/PATH</b> -- absolute file path (alternative form; only &quot;localhost&quot; host is supported)</li> <li><b>file:/ABS/PATH</b> -- absolute file path (alternative form)</li> <li><b>file:REL/PATH</b> -- relative file path</li> <li><b>file://-</b> -- stdin</li> <li><b>file:-</b> -- stdin (alternative form)</li>
</ul><p>Examples:</p> <ul> <li><b>pulse://default</b></li> <li><b>pulse://alsa_input.pci-0000_00_1f.3.analog-stereo</b></li> <li><b>alsa://hw:1,0</b></li> <li><b>file:///home/user/test.wav</b></li> <li><b>file://localhost/home/user/test.wav</b></li> <li><b>file:/home/user/test.wav</b></li> <li><b>file:./test.wav</b></li> <li><b>file:-</b></li>
</ul><p>The list of supported schemes and file formats can be retrieved using <b>--list-supported</b> option.</p>
<p>If the <b>--input</b> is omitted, the default driver and device are selected.</p>
<p>The <b>--input-format</b> option can be used to force the input file format. If it is omitted, the file format is auto-detected. This option is always required when the input is stdin.</p>
<p>The path component of the provided URI is <i>percent-decoded</i>. For convenience, unencoded characters are allowed as well, except that <b>%</b> should be always encoded as <b>%25</b>.</p>
<p>For example, the file named <b>/foo/bar%/[baz]</b> may be specified using either of the following URIs: <b>file:///foo%2Fbar%25%2F%5Bbaz%5D</b> and <b>file:///foo/bar%25/[baz]</b>.</p> <h3>Multiple slots</h3>
<p>Multiple sets of endpoints can be specified to send media to multiple addresses.</p>
<p>Such endpoint sets are called slots. All slots should have the same set of endpoint types (source, repair, etc) and should use the same protocols for them.</p> <h3>SO_REUSEADDR</h3>
<p>If <b>--reuseaddr</b> option is provided, <b>SO_REUSEADDR</b> socket option will be enabled for all sockets.</p>
<p>For TCP, it allows immediately reusing recently closed socket in TIME_WAIT state, which may be useful you want to be able to restart server quickly.</p>
<p>For UDP, it allows multiple processes to bind to the same address, which may be useful if you're using systemd socket activation.</p>
<p>Regardless of the option, <b>SO_REUSEADDR</b> is always disabled when binding to ephemeral port.</p> <h3>Time units</h3> <dl> 
<dt><b><i>TIME</i> should have one of the following forms:</b></dt> 
<dd>123ns; 1.23us; 1.23ms; 1.23s; 1.23m; 1.23h;</dd>
</dl><h3>Size units</h3> <dl> 
<dt><b><i>SIZE</i> should have one of the following forms:</b></dt> 
<dd>123; 1.23K; 1.23M; 1.23G;</dd>
</dl><h2>EXAMPLES</h2> <h3>Endpoint examples</h3>
<p>Send file to receiver with one bare RTP endpoint:</p> 
<pre>$ roc-send -vv -i file:./input.wav -s rtp://192.168.0.3:10001
</pre>
<p>Send file to receiver with IPv4 source, repair, and control endpoints:</p> 
<pre>$ roc-send -vv -i file:./input.wav -s rtp+rs8m://192.168.0.3:10001 \
    -r rs8m://192.168.0.3:10002 -c rtcp://192.168.0.3:10003
</pre>
<p>Send file to receiver with IPv6 source, repair, and control endpoints:</p> 
<pre>$ roc-send -vv -i file:./input.wav -s rtp+rs8m://[2001:db8::]:10001 \
    -r rs8m://[2001:db8::]:10002 -r rtcp://[2001:db8::]:10003
</pre>
<p>Send file to two receivers, each with three endpoints:</p> 
<pre>$ roc-send -vv \
    -i file:./input.wav \
    -s rtp+rs8m://192.168.0.3:10001 -r rs8m://192.168.0.3:10002 \
        -c rtcp://192.168.0.3:10003 \
    -s rtp+rs8m://198.214.0.7:10001 -r rs8m://198.214.0.7:10002 \
        -c rtcp://198.214.0.7:10003
</pre>
<h3>I/O examples</h3>
<p>Capture sound from the default device (omit <b>-i</b>):</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001
</pre>
<p>Capture sound from the default ALSA device:</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 -i alsa://default
</pre>
<p>Capture sound from a specific PulseAudio device:</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 -i pulse://alsa_input.pci-0000_00_1f.3.analog-stereo
</pre>
<p>Send WAV file (guess format by extension):</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 -i file:./input.wav
</pre>
<p>Send WAV file (specify format manually):</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 -i file:./input.file --input-format wav
</pre>
<p>Send WAV from stdin:</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 -i file:- --input-format wav &lt;./input.wav
</pre>
<p>Send WAV file (specify absolute path):</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 -i file:///home/user/input.wav
</pre>
<h3>Tuning examples</h3>
<p>Force a specific rate on the input device:</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 --rate=44100
</pre>
<p>Select the LDPC-Staircase FEC scheme and a larger block size:</p> 
<pre>$ roc-send -vv -i file:./input.wav -s rtp+ldpc://192.168.0.3:10001 \
    -r ldpc://192.168.0.3:10002 -c ldpc://192.168.0.3:10003 \
    --nbsrc=1000 --nbrpr=500
</pre>
<p>Select smaller packet length:</p> 
<pre>$ roc-send -vv -i file:./input.wav -s rtp+ldpc://192.168.0.3:10001 \
    --packet-len 2500us
</pre>
<p>Select lower I/O latency and frame length:</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 \
    --io-latency=20ms --frame-len 4ms
</pre>
<p>Manually specify resampling parameters:</p> 
<pre>$ roc-send -vv -s rtp://192.168.0.3:10001 \
    --resampler-backend=speex --resampler-profile=high
</pre>
<p>Perform latency tuning on sender instead of receiver:</p> 
<pre>$ roc-recv -vv -o pulse://default -s rtp+rs8m://0.0.0.0:10001 \
    -r rs8m://0.0.0.0:10002 -c rtcp://0.0.0.0:10003 \
    --latency-profile=intact --target-latency=200ms
$ roc-send -vv -i file:./input.wav -s rtp+rs8m://192.168.0.3:10001 \
    -r rs8m://192.168.0.3:10002 -c rtcp://192.168.0.3:10003 \
    --latency-profile=gradual --target-latency=200ms
</pre>
<h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are supported:</p> <dl> 
<dt><b>NO_COLOR</b></dt> 
<dd>By default, terminal coloring is automatically detected. This environment variable can be set to a non-empty string to disable terminal coloring. It has lower precedence than <b>--color</b> option.</dd> 
<dt><b>FORCE_COLOR</b></dt> 
<dd>By default, terminal coloring is automatically detected. This environment variable can be set to a positive integer to enable/force terminal coloring. It has lower precedence than <b>NO_COLOR</b> variable and <b>--color</b> option.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>roc-recv(1)</b>, and the Roc web site at <i>https://roc-streaming.org/</i></p> <h2>BUGS</h2>
<p>Please report any bugs found via GitHub (<i>https://github.com/roc-streaming/roc-toolkit/</i>).</p> <h2>AUTHORS</h2>
<p>See authors page on the website for a list of maintainers and contributors (<i>https://roc-streaming.org/toolkit/docs/about_project/authors.html</i>).</p> <h2>COPYRIGHT</h2>
<p>2024, Roc Streaming authors</p>

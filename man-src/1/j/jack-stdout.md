---
title: "jack-stdout(1)"
name: "jack-stdout"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-stdout/"
description: "jack-stdout – write JACK audio data to stdout"
---

<p>jack-stdout – write JACK audio data to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>jack-stdout [OPTIONS] port1 [ port2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>jack-stdout</b> captures audio from JACK and writes raw data to standard-output.</p>
<p>The number of given ports detemine the number of audio channels that are used. If more than one channel is given, the audio-sample data will be interleaved.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bitdepth </b><i>BITS</i></dt> 

</dl>
<p>Specify the bit-depth of each sample. For integer-encoding this can be 16 or 24. The default is 16. This setting is only used for integer encoding: Floating-point samples will always be 32 bit wide.</p>

<dl> 
<dt><b>-d</b>, <b>--duration</b> <i>SEC</i></dt> 

</dl>
<p>Specify the time for which jack-stdout should run in seconds. A value less than 1 means to run indefinitely. The default is 0.</p>

<dl> 
<dt><b>-e</b>, <b>--encoding</b> <i>FORMAT</i></dt> 

</dl>
<p>Set the output format of the data: signed-integer, unsigned-integer, floating-point (default: signed)</p>

<dl> 
<dt><b>-n</b>, <b>--name</b> <i>CLIENTNAME</i></dt> 

</dl>
<p>Set JACK client name (default: jstdout)</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 

</dl>
<p>Print a brief usage information</p>

<dl> 
<dt><b>-L</b>, <b>--little-endian</b></dt> 

</dl>
<p>Write little-endian data or native-byte-order float (this is the default)</p>

<dl> 
<dt><b>-B</b>, <b>--big-endian</b></dt> 

</dl>
<p>Output big-endian data or swap the byte-order of floating-point</p>

<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 

</dl>
<p>Inhibit usual output. This affects information and buffer-overflow warnings but not setup-errors.</p>

<dl> 
<dt><b>-S</b>, <b>--bufsize</b> <i>SAMPLES</i></dt> 

</dl>
<p>Choose the internal buffer-size in samples. The default size is 65536. The given value will be multiplied by the number of channels and bit-depth to get the size of the ring-buffer.</p>
 <h2>EXAMPLES</h2>
<pre>  jack-stdout xmms_0:out_1 xmms_0:out_2 \
  | mono  ~/Desktop/Downloads/JustePort.exe - 10.0.1.6 0
  jack-stdout -b 24 -e unsigned -B system:capture_1 system:capture_2 \
  | sox -t raw -r 48k -e unsigned -b 24 -B -c 2 - /tmp/recording.wav
  jack-stdout system:capture_1 system:capture_2 \
  | oggenc -r -R 48000 -B 16 -C 2 - \
  &gt; /tmp/recording.ogg
  jack-stdout system:capture_1 \
  | oggenc -r -R 48000 -B 16 -C 1 - \
  | oggfwd -p -n &quot;my live stream&quot; localhost 5900 hackme live.ogg</pre> <h2>AUTHOR</h2>
<p>Robin Gareus &lt;robin@gareus.org&gt;.</p> <h2>SEE ALSO</h2>
<p>http://jackaudio.org/,</p>

---
title: "jack-stdin(1)"
name: "jack-stdin"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack-stdin/"
description: "jack-stdin – write JACK audio data to stdin"
---

<p>jack-stdin – write JACK audio data to stdin</p> <h2>SYNOPSIS</h2>
<pre><code>jack-stdin [OPTIONS] port1 [ port2 ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>jack-stdin</b> reads raw audio data from standard-input and writes it to a JACK audio port.</p>
<p>The number of given ports detemine the number of audio channels that are used. If more than one channel is given, the input audio-sample data needs to be interleaved.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bitdepth </b><i>BITS</i></dt> 

</dl>
<p>Specify the bit-depth of each sample. For integer-encoding this can be 16 or 24. The default is 16. This setting is only used for integer encoding: Floating-point samples will always be 32 bit wide.</p>

<dl> 
<dt><b>-d</b>, <b>--duration</b> <i>SEC</i></dt> 

</dl>
<p>Specify the time for which jack-stdin should run in seconds. A value less than 1 means to run indefinitely. The default is 0 which reads until end-of-file.</p>

<dl> 
<dt><b>-e</b>, <b>--encoding</b> <i>FORMAT</i></dt> 

</dl>
<p>Set the input format of the data: signed-integer, unsigned-integer, floating-point (default: signed)</p>

<dl> 
<dt><b>-n</b>, <b>--name</b> <i>CLIENTNAME</i></dt> 

</dl>
<p>Set JACK client name (default: jstdin)</p>

<dl> 
<dt><b>-f</b>, <b>--file</b> <i>FILENAME</i></dt> 

</dl>
<p>Read data from given file instead of standard-input.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 

</dl>
<p>Print a brief usage information</p>

<dl> 
<dt><b>-p</b>, <b>--prebuffer</b> <i>PERCENT</i></dt> 

</dl>
<p>Pre-fill the buffer before starting audio output to JACK (default 50.0%). NOTE: disable pre-buffering (-p 0) or use a small buffer size to play back very short samples.</p>

<dl> 
<dt><b>-L</b>, <b>--little-endian</b></dt> 

</dl>
<p>The input-data is in little-endian byte-order or native-byte-order float (this is the default)</p>

<dl> 
<dt><b>-B</b>, <b>--big-endian</b></dt> 

</dl>
<p>Interpret input audio data in big-endian byte-order or swap the byte-order of floating-point.</p>

<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 

</dl>
<p>Inhibit usual output. This affects information and buffer-overflow warnings but not setup-errors.</p>

<dl> 
<dt><b>-S</b>, <b>--bufsize</b> <i>SAMPLES</i></dt> 

</dl>
<p>Choose the internal buffer-size in samples. The default size is 65536. The given value will be multiplied by the number of channels and bit-depth to get the size of the ring-buffer. Note: the buffersize must be larger than JACK's period size.</p>
 <h2>EXAMPLES</h2>
<pre>  jack-stdout vlc_31994:out_1 vlc_31994:out_2 \
	| sox -t raw -r 48k -e signed -b 16 -c 2 - \
	      -t raw -r 48k -e signed -b 16 -c 2 - \
	   tremolo 5 100 \
	| ./jack-stdin system:playback_1 system:playback_2
  cat /dev/dsp \
	| jack-stdin system:playback_1 system:playback_2</pre> <h2>KNOWN ISSUES</h2>
<p>jack-stdin is not suitable to play-back files shorter than twice the jack-period size.</p>
 <h2>AUTHOR</h2>
<p>Robin Gareus &lt;robin@gareus.org&gt;.</p> <h2>SEE ALSO</h2>
<p>http://jackaudio.org/,</p>

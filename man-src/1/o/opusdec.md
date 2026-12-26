---

title: "opusdec(1)"
name: "opusdec"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opusdec/"
description: "opusdec – decode audio in Opus format to Wave or raw PCM"
---

<p>opusdec – decode audio in Opus format to Wave or raw PCM</p>
 <h2>SYNOPSIS</h2>
<pre><code>opusdec [ -hV ] [ --quiet ] [ --rate
    Hz ] [ --force-stereo ] [ --gain dB ] [ --no-dither
    ] [ --float ] [ --force-wav ] [ --packet-loss pct ] [
    --save-range file ] input.opus [ output.wav ]</code></pre><h2>DESCRIPTION</h2>
<p><b>opusdec</b> decodes Opus URLs or files to uncompressed Wave or raw PCM.</p>
<p>In URLs, the <b>file</b> , <b>http</b> , and <b>https</b> schemes are supported unless HTTP support was disabled at build time.</p>
<p>If the input file is specified as <b>-</b> , then <b>opusdec</b> will read from stdin. Likewise, an output filename of <b>-</b> will cause output to be to stdout.</p>
<p>If no output is specified <b>opusdec</b> will attempt to play the audio in realtime if it supports audio playback on your system.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Show help message</dd> 
<dt>-V, --version</dt> 
<dd>Show version information</dd> 
<dt>--quiet</dt> 
<dd>Suppresses program output</dd> 
<dt>--rate n</dt> 
<dd>Force decoding at sampling rate n Hz</dd> 
<dt>--force-stereo</dt> 
<dd>Force decoding to stereo</dd> 
<dt>--gain n</dt> 
<dd>Adjust the output volume n dB, negative values make the signal quieter</dd> 
<dt>--no-dither</dt> 
<dd>Do not dither 16-bit output</dd> 
<dt>--float</dt> 
<dd>Output 32-bit floating-point samples instead of 16-bit integer samples</dd> 
<dt>--force-wav</dt> 
<dd>Force including a Wave header on output (e.g. for non-wav extensions and stdout)</dd> 
<dt>--packet-loss n</dt> 
<dd>Simulate n % random Opus packet loss</dd> 
<dt>--save-range file</dt> 
<dd>Save check values for every frame to a file  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Decode a file <b>input.opus</b> to <b>output.wav</b></p>
<p>opusdec input.opus output.wav</p>
<p>Play a file <b>input.opus</b></p>
<p>opusdec input.opus</p>
<p>Re-encode a high bitrate Opus file to a lower rate</p>
<p>opusdec --force-wav input.opus - | opusenc --bitrate 64 - output.opus</p>
<p>Play an http stream <b>http://icecast.somwhere.org:8000/stream.opus</b> on a system with pulseaudio <br/> <i>(press ctrl-c to quit)</i></p>
<p>padsp opusdec http://icecast.somwhere.org:8000/stream.opus</p>
 <h2>AUTHORS</h2>
<p>Jean-Marc Valin &lt;jmvalin@jmvalin.ca&gt; <br/> Gregory Maxwell &lt;greg@xiph.org&gt;</p>
 <h2>BUGS</h2>
<p>Opusdec does not currently reject all invalid files which it should reject. It also doesn't provide very helpful output for the corrupted files it does reject. Use <b><a href="/docs/linux/man/1-opusinfo/">opusinfo</a></b>(1) for somewhat better diagnostics.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opusenc/">opusenc</a></b>(1), <b><a href="/docs/linux/man/1-opusinfo/">opusinfo</a></b>(1)</p>

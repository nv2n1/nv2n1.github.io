---
title: "alsa_delay(1)"
name: "alsa_delay"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alsa_delay/"
description: "alsa_delay – measure round-trip latency of a soundcard"
---

<p>alsa_delay – measure round-trip latency of a soundcard</p> <h2>SYNOPSIS</h2>
<pre><code>alsa_delay playdev captdev fsamp frsize nfrags</code></pre><h2>DESCRIPTION</h2>
<p>This tool can be used to measure the round-trip latency of a soundcard. To do this, start the program and connect like this:</p>
<pre>  alsa_delay -&gt; playdev -&gt; cable from soundcard output to input -&gt; captdev -&gt; alsa_delay</pre>
<p><b>alsa_delay</b> should be able to measure the round-trip latency with an accuracy of around 1/1000 of a sample. The assumption is, that the latency is more or less independent of frequency, and that the cable between soundcard output and input has virtually zero latency.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>playdev</b></dt> 
<dd>ALSA playback device (e.g.: hw:0)</dd> 
<dt><b>captdev</b></dt> 
<dd>ALSA capture device (e.g.: hw:0)</dd> 
<dt><b>fsamp</b></dt> 
<dd>Sample rate (e.g.: 48000)</dd> 
<dt><b>frsize</b></dt> 
<dd>Period size (e.g.: 256)</dd> 
<dt><b>nfrags</b></dt> 
<dd>Number of fragments (e.g.: 2)</dd>
</dl> <h2>EXAMPLES</h2>
<p>This will measure and display the round-trip latency of soundcard <b>hw:0</b> using 48kHz samplerate, and 10 fragments each 2048 samples.</p>
<pre>  alsa_delay hw:0 hw:0 48000 2048 10</pre> <h2>NOTES</h2>
<p><b>alsa_delay</b> is a port of <b>jack_delay</b> (by the same author) to ALSA.</p> <h2>AUTHOR</h2>
<p>zita-alsa-pcmi was written by Fons Adriaensen &lt;fons@linuxaudio.org&gt;.</p>
<p>This manual page was written by IOhannes m zmoelnig &lt;zmoelnig@iem.at&gt; for the Debian project (but may be used by others).</p>

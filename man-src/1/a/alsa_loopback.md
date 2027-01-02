---
title: "alsa_loopback(1)"
name: "alsa_loopback"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alsa_loopback/"
description: "alsa_loopback – loop back the first two channels of a alsa device to another device"
---

<p>alsa_loopback – loop back the first two channels of a alsa device to another device</p> <h2>SYNOPSIS</h2>
<pre><code>alsa_loopback playdev captdev fsamp frsize nfrags</code></pre><h2>DESCRIPTION</h2>
<p>This tool is mainly for testing whether a given soundcard works with the <b>zita-alsa-pcmi</b> library. It will send the 1st two channels of the given capture device to the playback device, using the specified settings.</p>
<p>Note, that this might give massive (ear and equipment damaging) feedback if your capture device is connected to a microphone near some speakers connected to the playback device.</p> <h2>ARGUMENTS</h2>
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
<p>This will loopback the 1st two channels of <b>hw:0</b> to <b>hw:1</b> using 48kHz samplerate, and 10 fragments each 2048 samples.</p>
<pre>  alsa_loopback hw:0 hw:1 48000 2048 10</pre> <h2>AUTHOR</h2>
<p>zita-alsa-pcmi was written by Fons Adriaensen &lt;fons@linuxaudio.org&gt;.</p>
<p>This manual page was written by IOhannes m zmoelnig &lt;zmoelnig@iem.at&gt; for the Debian project (but may be used by others).</p>

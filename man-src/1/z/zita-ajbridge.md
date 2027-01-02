---
title: "zita-ajbridge(1)"
name: "zita-ajbridge"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zita-ajbridge/"
description: "zita-a2j, zita-j2a – Use ALSA device as a Jack client, with resampling."
---

<p>zita-a2j, zita-j2a – Use ALSA device as a Jack client, with resampling.</p> <h2>SYNOPSIS</h2>
<pre><code>zita-a2j [options]
zita-j2a [options]</code></pre><h2>DESCRIPTION</h2>
<p>These two programs allow one to use an ALSA device as a Jack client, to provide additional capture (zita-a2j) or playback (zita-j2a) channels. Functionally they are equivalent to alsa_in and alsa_out that come with Jack, but they will provide much better audio quality.</p>
<p>The resampling ratio will typically be stable within a few parts per million and change only very smoothly. Delay will be stable as well even under worse case conditions, e.g. the Jack client running near the end of the cycle.</p>
<p>The ALSA device should be a 'hw:' one, i.e. direct access to a soundcard and not an ALSA 'plug' device. A well-working Jack system is assumed, running in real-time mode.</p>
<p>The sample rate can be the same as Jack's one, or different. Minimum delay is obtained by running the alsa device at a lower period size than Jack. This can be done safely as the alsa thread will run at a higher priority, and apart from copying to an internal buffer no work is done there. There are no restrictions on the product of period_size and number_of_periods as there are for alsa_in and alsa_out.</p>
<p>Resampling is performed using the zita-resampler library. The <b>-Q</b> option sets the resampling quality. The parameter value is half the length (i.e. the delay) of the multiphase filter used for resampling, expressed in samples at the lower of the two sample rates. This mainly affects the shape of the frequency response near the Nyquist frequency. It is normally not necessary to use this option as an optimum value depending both the sample rates is chosen automatically. The available range is 16..96.</p>
<p>The <b>-S</b> option disables resampling. This requires that the device is synced via word-clock to the one used by Jack.</p>
<p>The <b>-L</b> option forces the ALSA interface to 2 channels and 16-bit sample format. This may be required when a2j or j2a is used with ALSA's 'loop' device, if the other end doesn't accept more than 2 channels or floating point samples. This option must not be used otherwise.</p>
<p>Both programs will optionally print some information four times per second. The first number is the average loop error over the last quarter second, in samples. It should be reduced to small randowm values close to zero after 15 seconds or so. The second is the dynamic correction factor of the nominal resampling ratio. This should converge to a value close to one and not move much.</p>
<p>Small variations in these numbers will be seen when Jack apps are started or stopped. This is normal. Anything else isn't - please report.</p>
<p>When starting, and in case of major trouble, the 'Starting synchronisation' message will be printed. A restart can happen if there is a timeout on the Jack server, e.g. when a client crashed or terminated in a dirty way.</p>
<p>Jack1 will skip one or more cycles when new apps are started, or when a large number of port connections is done in a short time. This may interrupt the audio signal, but should otherwise not have any ill consequences nor require a restart.</p>
<p>Both zita-a2j and zita-j2a will suspend operation while Jack is in 'freewheeling' mode.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print command line and options summary.</dd> 
<dt><b>-j</b> &lt;name&gt;</dt> 
<dd>Jack client name [zita-a2j or zita-j2a].</dd> 
<dt><b>-d</b> &lt;device&gt;</dt> 
<dd>ALSA device [none].</dd> 
<dt><b>-r</b> &lt;rate&gt;</dt> 
<dd>Sample rate [48000].</dd> 
<dt><b>-p</b> &lt;period&gt;</dt> 
<dd>Period size [256].</dd> 
<dt><b>-n</b> &lt;nfrags&gt;</dt> 
<dd>Number of fragments [2].</dd> 
<dt><b>-c</b> &lt;nchannels&gt;</dt> 
<dd>Number of channels [2].</dd> 
<dt><b>-Q</b> &lt;quality&gt;</dt> 
<dd>Resampling quality [auto].</dd> 
<dt><b>-S</b></dt> 
<dd>Word clock sync, disable resampling.</dd> 
<dt><b>-I</b> &lt;samples&gt; [0]</dt> 
<dd>(zita-a2j only) Latency correction. The value is added to the latency property set on the Jack ports.</dd> 
<dt><b>-O</b> &lt;samples&gt; [0]</dt> 
<dd>(zita-j2a only) Latency correction. The value is added to the latency property set on the Jack ports.</dd> 
<dt><b>-L</b></dt> 
<dd>Force 2 channels and 16-bit sample format.</dd> 
<dt><b>-v</b></dt> 
<dd>Print tracing information.</dd>
</dl> <h2>AUTHOR</h2>
<p>The zita-a2j and zita-j2a programs were written by Fons Adriaensen &lt;fons@linuxaudio.org&gt;. This manual page was written by Robin Gareus &lt;robin@gareus.org&gt; and Fons Adriaensen.</p>

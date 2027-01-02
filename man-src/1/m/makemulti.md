---
title: "makemulti(1)"
name: "makemulti"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makemulti/"
description: "jconv – is a Convolution Engine for JACK using FFT-based partitioned convolution with multiple partition sizes."
---

<p>jconv – is a Convolution Engine for JACK using FFT-based partitioned convolution with multiple partition sizes.</p> <h2>SYNOPSIS</h2>
<pre><code>jconv [options][config-file][connect-file]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>jconv</b> program.</p>
<p><b>jconv</b> is a Convolution Engine for JACK, based on FFT convolution using the convolution engine for reverberation processing. This distributes the calculation over up to five threads, one for each partition size, running at priorities just below the the one of JACK's processing thread.</p>
<p>To run this program you need config file and wav file for convolution. Demo config files you can find in /usr/share/jack-jconv/config-files directory. <br/> (You have to edit path to your convolution wav file) <br/> Set of wav files you can download from Fons Adriaensen's web pages http://www.kokkinizita.net/linuxaudio/downloads/index.html (jconv-reverbs.tar.bz2) or you can use another convolution files which are supported by libsndfile.</p>
<p>Some other info can be found in README and README.COFNFIG files in /usr/share/doc/jack-jconv.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display short help</dd> 
<dt><b>-v</b></dt> 
<dd>Print partition list to stdout [off]</dd> 
<dt><b>-L &lt;nframes&gt;</b></dt> 
<dd>Try to compensate &lt;nframes&gt; latency</dd> 
<dt><b>-M</b></dt> 
<dd>Use the FFTW_MEASURE option [off]</dd> 
<dt><b>-N &lt;name&gt;</b></dt> 
<dd>Name to use as JACK client [jconv]</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jackd/">jackd</a></b>(1),</p> <h2>AUTHOR</h2>
<p>jconv was written by Fons Adriaensen &lt;fons@kokkinizita.net&gt;.</p>
<p>This manual page was written by Debian Multimedia Maintainers &lt;pkg-multimedia-maintainers@lists.alioth.debian.org&gt;, for the Debian project (but may be used by others).</p>

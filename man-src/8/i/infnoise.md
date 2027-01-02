---
title: "infnoise(8)"
name: "infnoise"
section: "8"
letter: "i"
url: "/docs/linux/man/8-infnoise/"
description: "infnoise – Infinite Noise TRNG driver"
---

<p>infnoise – Infinite Noise TRNG driver</p> <h2>SYNOPSIS</h2>
<pre><code>infnoise --help
infnoise --version
infnoise --list-devices
infnoise [--debug] [--dev-random] [--raw] [--multiplier &lt;value&gt;] [--no-output] [--pidfile &lt;file&gt;] [--daemon] [--serial &lt;serial&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>infnoise</b> provides access to the Infinite Noise True Random Number Generator and allows the data it generates to be fed into the system's random number generator.</p>
<p><b>infnoise --help</b> shows a short summary of the options.</p>
<p><b>infnoise --version</b> displays the program's version information.</p>
<p><b>infnoise --list-devices</b> lists all the supported TRNG devices present on the system.</p>
<p><b>infnoise</b> reads random data from a TRNG and outputs filtered random data to its standard output. The various options control the program's behaviour.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>measures the quality of the data obtained from the TRNG. It is typically used with --no-output as a sanity test.</dd> 
<dt><b>--dev-random</b></dt> 
<dd>adds the filtered data to the system's entropy pool instead of sending it to its standard output.</dd> 
<dt><b>--raw</b></dt> 
<dd>disables output whitening.</dd> 
<dt><b>--multiplier</b>&lt;<i>value</i>&gt;</dt> 
<dd>writes 256 bits × <i>value</i> for every 512 bits written to the Keccak sponge; the default of 0 means to write all the available entropy, without multiplying it.</dd> 
<dt><b>--no-output</b></dt> 
<dd>disables output of random data.</dd> 
<dt><b>--pidfile</b>&lt;<i>file</i>&gt;</dt> 
<dd>stores the process' identifier in <i>file</i>.</dd> 
<dt><b>--daemon</b></dt> 
<dd>starts the program as a daemon.</dd> 
<dt><b>--serial</b>&lt;<i>serial</i>&gt;</dt> 
<dd>uses the device matching the specified <i>serial</i>.</dd>
</dl>

---
title: "icepll(1)"
name: "icepll"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icepll/"
description: "icepll – compute PLL parameters for iCE40"
---

<p><b></b> <b></b><b>icepll </b><b>- compute PLL parameters for iCE40</b> <b></b><b></b> <br/> <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>  icepll [options]</code></pre><h2>DESCRIPTION</h2>
<p>Computes PLL divisors and VCO frequency, given an input frequency and desired output frequency.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-i</b> &lt;input_freq_mhz&gt;</b></dt> 
<dd>PLL Input Frequency (default: 12 MHz)</dd> 
<dt><b><b>-o</b> &lt;output_freq_mhz&gt;</b></dt> 
<dd>PLL Output Frequency (default: 60 MHz)</dd> 
<dt><b><b>-S</b></b></dt> 
<dd>Disable SIMPLE feedback path mode</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Sebastian Kuzminsky &lt;seb@highlab.com&gt; for the Debian project (and may be used by others).</p>

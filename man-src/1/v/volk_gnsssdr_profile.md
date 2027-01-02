---
title: "volk_gnsssdr_profile(1)"
name: "volk_gnsssdr_profile"
section: "1"
letter: "v"
url: "/docs/linux/man/1-volk_gnsssdr_profile/"
description: "volk_gnsssdr_profile – Profiler application for libvolk_gnsssdr functions."
---

<p><b>volk_gnsssdr_profile</b> - Profiler application for libvolk_gnsssdr functions.</p> <h2>SYNOPSIS</h2>
<pre><code>volk_gnsssdr_profile [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The Vector-Optimized Library of Kernels of GNSS-SDR (VOLK_GNSSSDR) is a software library that provides developers with an interface to use Single Input - Multiple Data (SIMD) instructions, which are of special interest for operations that are in the receiver's critical path of the processing load.</p>
<dl> 
<dt>Processors providing SIMD instruction sets compute with multiple processing</dt> 
<dd>elements that perform the same operation on multiple data points simultaneously, thus exploiting data-level parallelism, an can be found in most modern desktop and laptop personal computers. In a nutshell, VOLK_GNSSSDR implements in assembly language optimized versions of computationally-intensive operations for different processor architectures that are commonly found in modern computers. In order to use the most optimized version for the specific processor(s) of the host machine running the software receiver (that is, the implementation than runs the fastest).</dd> 
<dt><b>volk_gnsssdr_profile</b> is a program that tests all known VOLK_GNSSSDR</dt> 
<dd>kernels (that is, basic processing components like adders, multipliers, correlators, and much more) for each architecture supported by the host machine, measuring their performance. When finished, the profiler writes to $HOME/.volk_gnsssdr/volk_gnsssdr_config the best architecture for each VOLK_GSSSDR function. This file is read when using a function to know the best version to execute.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>volk_gnsssdr_profile</b> takes the following options:</p>
<dl> 
<dt><b>-h</b> [ <b>--help</b> ] Print help message.</dt> 
 
<dt><b>-b</b> [ <b>--benchmark</b> ] [ <b>=arg(=1)</b> ] (<b>=0</b>) Run all kernels (benchmark mode).</dt> 
 
<dt><b>-t</b> [ <b>--tol</b> ] &lt;arg&gt; (<b>=9.99999997e-07</b>) Set the default error tolerance for tests.</dt> 
 
<dt><b>-v</b> [ <b>--vlen</b> ] &lt;arg&gt; (<b>=8111</b>) Set the default vector length for tests.</dt> 
 
<dt><b>-i</b> [ <b>--iter</b> ] &lt;arg&gt; (<b>=1987</b>) Set the default number of test iterations per kernel.</dt> 
 
<dt><b>-R</b> [ <b>--tests-regex</b> ] &lt;arg&gt; Run tests matching regular expression.</dt> 
 
<dt><b>-u</b> [ <b>--update</b> ] [ <b>=arg(=1)</b> ] (<b>=0</b>) Run only kernels missing from config; use -R to further restrict the candidates.</dt> 
 
<dt><b>-n</b> [ <b>--dry-run</b> ] [ <b>=arg(=1)</b> ] (<b>=0</b>) Dry run. Respect other options, but do not write to file.</dt> 
 
<dt><b>-j</b> [ <b>--json</b> ] <i>&lt;arg&gt;</i> JSON output file.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>gnss-sdr</b>(1)</p>
<dl> 
<dt>Check https://gnss-sdr.org for more information.</dt> 

</dl> <h2>HISTORY</h2>
<p>This library was originally developed by Andres Cecilia Luque in the framework of the Summer of Code in Space program (SOCIS 2014) by the European Space Agency (ESA), and then integrated into <b>gnss-sdr</b>. This software is based on the VOLK library https://www.libvolk.org/</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Andres Cecilia Luque (a.cecilia.luque@gmail.com)</p>
<dl> 
<dt>Carles Fernandez-Prades (carles.fernandez@cttc.es)</dt> 

</dl>

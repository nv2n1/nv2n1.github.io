---
title: "libpfm_intel_icx_unc_iio(3)"
name: "libpfm_intel_icx_unc_iio"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_icx_unc_iio/"
description: "libpfm_intel_icx_unc_iio – support for Intel IcelakeX Server IIO uncore PMU"
---

<p>libpfm_intel_icx_unc_iio – support for Intel IcelakeX Server IIO uncore PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: icx_unc_iio[0-5]
PMU desc: Intel IcelakeX IIO uncore PMU</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel IcelakeX IIO (I/O controller) uncore PMU. Each IIO PMU implements 4 generic counters and free running counters (not yet supported by libpfm4). The current version of libpfm4 does not expose the <b>fc_mask</b> and <b>ch_mask</b> filter because these are hardcoded in the events provided by the library.</p> <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel IcelakeX IIO uncore PMU:</p>
<dl> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a threshold modifier (t) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>t</b></dt> 
<dd>Set the threshold value. When set to a non-zero value, the counter counts the number of IIO clockticks in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].</dd> 
<dt><b>i</b></dt> 
<dd>Invert the threshold (t) test from strictly greater than to less or equal to. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>

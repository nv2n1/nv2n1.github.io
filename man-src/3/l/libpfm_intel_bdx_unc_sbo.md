---
title: "libpfm_intel_bdx_unc_sbo(3)"
name: "libpfm_intel_bdx_unc_sbo"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_bdx_unc_sbo/"
description: "libpfm_intel_bdx_unc_sbo – support for Intel Broadwell Server S-Box uncore PMU"
---

<p>libpfm_intel_bdx_unc_sbo – support for Intel Broadwell Server S-Box uncore PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: bdx_unc_sbo
PMU desc: Intel Broadwell Server S-Box uncore PMU</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel Broadwell server Ring Transfer unit (S-Box) uncore PMU. This PMU model only exists on various Broadwell server models (79, 86).</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel Broadwell server S-Box uncore PMU:</p>
<dl> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a threshold modifier (t) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>t</b></dt> 
<dd>Set the threshold value. When set to a non-zero value, the counter counts the number of HA cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:15].</dd> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the threshold or edge filter. If set, the event counts when strictly less than N occurrences occur per cycle if threshold is set to N. When invert is set, then threshold must be set to non-zero value. If set, the event counts when the event transitions from occurring to not occurring (falling edge) when edge detection is set. This is a boolean modifier</dd> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the threshold or edge filter. If set, the event counts when strictly less than N occurrences occur per cycle if threshold is set to N. When invert is set, then threshold must be set to non-zero value. If set, the event counts when the event transitions from occurring to not occurring (falling edge) when edge detection is set. This is a boolean modifier  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>

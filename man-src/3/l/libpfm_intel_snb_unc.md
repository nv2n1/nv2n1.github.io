---
title: "libpfm_intel_snb_unc(3)"
name: "libpfm_intel_snb_unc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_snb_unc/"
description: "libpfm_intel_snb_unc – support for Intel Sandy Bridge uncore PMU"
---

<p>libpfm_intel_snb_unc – support for Intel Sandy Bridge uncore PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: snb_unc_cbo0, snb_unc_cbo1, snb_unc_cbo2, snb_unc_cbo3
PMU desc: Intel Sandy Bridge C-box uncore</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel Sandy Bridge client part (model 42) uncore PMU. The support is currently limited to the Coherency Box, so called C-Box for up to 4 physical cores.</p>
<p>Each physical core has an associated C-Box which it uses to communicate with the L3 cache. The C-boxes all support the same set of events. However, Core 0 C-box (snb_unc_cbo0) supports an additional uncore clock ticks event: <b>UNC_CLOCKTICKS</b>.</p>

 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel Sandy Bridge C-Box uncore PMU:</p>
<dl> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the event. The counter will now count cycles in which the event is <b>not</b> occurring. This is a boolean modifier</dd> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a counter mask modifier (m) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>c</b></dt> 
<dd>Set the counter mask value. The mask acts as a threshold. The counter will count the number of cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].  </dd>
</dl>
<p>Both the <b>UNC_CBO_CACHE_LOOKUP</b> and <b>UNC_CBO_XSNP_RESPONSE</b> requires two umasks to be valid. For <b>UNC_CBO_CACHE_LOOKUP</b> the first umask must be one of the MESI state umasks, the second has to be one of the filters. For <b>UNC_CBO_XSNP_RESPONSE</b> the first umask must be one of the snoop types, the second has to be one of the filters.</p>
 <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>

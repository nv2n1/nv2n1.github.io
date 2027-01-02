---
title: "libpfm_intel_spr_unc_cha(3)"
name: "libpfm_intel_spr_unc_cha"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_spr_unc_cha/"
description: "libpfm_intel_spr_unc_cha – support for Intel IcelakeX Server CHA uncore PMU"
---

<p>libpfm_intel_spr_unc_cha – support for Intel IcelakeX Server CHA uncore PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: spr_unc_cha[0-59]
PMU desc: Intel SapphireRapids CHA uncore PMU</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel SapphireRapids CHA (coherency and home agent) uncore PMU. There is one CHA-box PMU per physical core. Therefore there are up forty identical CHA PMU instances numbered from 0 up to possibly 59. On dual-socket systems, the number refers to the CHA PMUs on the socket where the program runs.</p>
<p>Each CHA PMU implements 4 generic counters.</p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel SapphireRapids CHA uncore PMU:</p>
<dl> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a threshold modifier (t) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>t</b></dt> 
<dd>Set the threshold value. When set to a non-zero value, the counter counts the number of CHA clockticks in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].</dd> 
<dt><b>i</b></dt> 
<dd>Invert the threshold (t) test from strictly greater than to less or equal to. This is a boolean modifier.  </dd>
</dl> <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>

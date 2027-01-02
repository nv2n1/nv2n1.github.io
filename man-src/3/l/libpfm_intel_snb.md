---
title: "libpfm_intel_snb(3)"
name: "libpfm_intel_snb"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_snb/"
description: "libpfm_intel_snb – support for Intel Sandy Bridge core PMU"
---

<p>libpfm_intel_snb – support for Intel Sandy Bridge core PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: snb
PMU desc: Intel Sandy Bridge
PMU name: snb_ep
PMU desc: Intel Sandy Bridge EP</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel Sandy Bridge core PMU. It should be noted that this PMU model only covers each core's PMU and not the socket level PMU. For that refer to the Sandy Bridge uncore PMU support.</p>
<p>On Sandy Bridge, the number of generic counters depends on the Hyperthreading (HT) mode. When HT is on, then only 4 generic counters are available. When HT is off, then 8 generic counters are available. The <b>pfm_get_pmu_info()</b> function returns the maximum number of generic counters in <b>num_cntrs.</b></p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel Sandy Bridge processors:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Measure at user level which includes privilege levels 1, 2, 3. This corresponds to <b>PFM_PLM3</b>. This is a boolean modifier.</dd> 
<dt><b>k</b></dt> 
<dd>Measure at kernel level which includes privilege level 0. This corresponds to <b>PFM_PLM0</b>. This is a boolean modifier.</dd> 
<dt><b>i</b></dt> 
<dd>Invert the meaning of the event. The counter will now count cycles in which the event is <b>not</b> occurring. This is a boolean modifier</dd> 
<dt><b>e</b></dt> 
<dd>Enable edge detection, i.e., count only when there is a state transition from no occurrence of the event to at least one occurrence. This modifier must be combined with a counter mask modifier (m) with a value greater or equal to one. This is a boolean modifier.</dd> 
<dt><b>c</b></dt> 
<dd>Set the counter mask value. The mask acts as a threshold. The counter will count the number of cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].</dd> 
<dt><b>t</b></dt> 
<dd>Measure on both threads at the same time assuming hyper-threading is enabled. This is a boolean modifier.</dd> 
<dt><b>ldlat</b></dt> 
<dd>Pass a latency threshold to the MEM_TRANS_RETIRED:LATENCY_ABOVE_THRESHOLD event. This is an integer attribute that must be in the range [1:65535]. It is required for this event. Note that the event must be used with precise sampling (PEBS).  </dd>
</dl> <h2>OFFCORE_RESPONSE events</h2>
<p>Intel Sandy Bridge provides two offcore_response events, like Intel Westmere. They are called OFFCORE_RESPONSE_0 and OFFCORE_RESPONSE_1.</p>
<p>Those events need special treatment in the performance monitoring infrastructure because each event uses an extra register to store some settings. Thus, in case multiple offcore_response events are monitored simultaneously, the kernel needs to manage the sharing of that extra register.</p>
<p>The offcore_response events are exposed as a normal events by the library. The extra settings are exposed as regular umasks. The library takes care of encoding the events according to the underlying kernel interface.</p>
<p>On Intel Sandy Bridge, the umasks are divided into three categories: request, supplier and snoop. The user must provide at least one umask for each category. The categories are shown in the umask descriptions.</p>
<p>There is also the special response umask called <b>ANY_RESPONSE</b>. When this umask is used then it overrides any supplier and snoop umasks. In other words, users can specify either <b>ANY_RESPONSE</b> <b>OR</b> any combinations of supplier + snoops.</p>
<p>In case no supplier or snoop is specified, the library defaults to using <b>ANY_RESPONSE</b>.</p>
<p>For instance, the following are valid event selections:</p>
<dl> 
<dt><b>OFFCORE_RESPONSE_0:DMND_DATA_RD:ANY_RESPONSE</b></dt> 
 
<dt><b>OFFCORE_RESPONSE_0:ANY_REQUEST</b></dt> 
 
<dt><b>OFFCORE_RESPONSE_0:ANY_RFO:LLC_HITM:SNOOP_ANY</b></dt> 

</dl>
<p>But the following are illegal:</p>

<dl> 
<dt><b>OFFCORE_RESPONSE_0:ANY_RFO:LLC_HITM:ANY_RESPONSE</b></dt> 
 
<dt><b>OFFCORE_RESPONSE_0:ANY_RFO:LLC_HITM:SNOOP_ANY:ANY_RESPONSE</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>libpfm_snb_unc(3)</p>
 <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>

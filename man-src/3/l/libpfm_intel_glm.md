---
title: "libpfm_intel_glm(3)"
name: "libpfm_intel_glm"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libpfm_intel_glm/"
description: "libpfm_intel_glm – support for Intel Goldmont core PMU"
---

<p>libpfm_intel_glm – support for Intel Goldmont core PMU</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;perfmon/pfmlib.h&gt;
PMU name: glm
PMU desc: Intel Goldmont</code></pre><h2>DESCRIPTION</h2>
<p>The library supports the Intel Goldmont core PMU. It should be noted that this PMU model only covers each core's PMU and not the socket level PMU.</p>
<p>On Goldmont, the number of generic counters is 4. There is no HyperThreading support. The <b>pfm_get_pmu_info()</b> function returns the maximum number of generic counters in <b>num_cntrs.</b></p>
 <h2>MODIFIERS</h2>
<p>The following modifiers are supported on Intel Goldmont processors:</p>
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
<dd>Set the counter mask value. The mask acts as a threshold. The counter will count the number of cycles in which the number of occurrences of the event is greater or equal to the threshold. This is an integer modifier with values in the range [0:255].  </dd>
</dl> <h2>OFFCORE_RESPONSE events</h2>
<p>Intel Goldmont provides two offcore_response events. They are called OFFCORE_RESPONSE_0 and OFFCORE_RESPONSE_1.</p>
<p>Those events need special treatment in the performance monitoring infrastructure because each event uses an extra register to store some settings. Thus, in case multiple offcore_response events are monitored simultaneously, the kernel needs to manage the sharing of that extra register.</p>
<p>The offcore_response events are exposed as normal events by the library. The extra settings are exposed as regular umasks. The library takes care of encoding the events according to the underlying kernel interface.</p>
<p>On Intel Goldmont, the umasks are divided into 4 categories: request, supplier and snoop and average latency. Offcore_response event has two modes of operations: normal and average latency. In the first mode, the two offcore_respnse events operate independently of each other. The user must provide at least one umask for each of the first 3 categories: request, supplier, snoop. In the second mode, the two offcore_response events are combined to compute an average latency per request type.</p>
<p>For the normal mode, there is a special supplier (response) umask called <b>ANY_RESPONSE</b>. When this umask is used then it overrides any supplier and snoop umasks. In other words, users can specify either <b>ANY_RESPONSE</b> <b>OR</b> any combinations of supplier + snoops. In case no supplier or snoop is specified, the library defaults to using <b>ANY_RESPONSE</b>.</p>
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

</dl>
<p>In average latency mode, <b>OFFCORE_RESPONSE_0</b> must be programmed to select the request types of interest, for instance, <b>DMND_DATA_RD</b>, and the <b>OUTSTANDING</b> umask must be set and no others. the library will enforce that restriction as soon as the <b>OUTSTANDING</b> umask is used. Then <b>OFFCORE_RESPONSE_1</b> must be set with the same request types and the <b>ANY_RESPONSE</b> umask. It should be noted that the library encodes events independently of each other and therefore cannot verify that the requests are matching between the two events. Example of average latency settings:</p>
<dl> 
<dt><b>OFFCORE_RESPONSE_0:DMND_DATA_RD:OUTSTANDING+OFFCORE_RESPONSE_1:DMND_DATA_RD:ANY_RESPONSE</b></dt> 
 
<dt><b>OFFCORE_RESPONSE_0:ANY_REQUEST:OUTSTANDING+OFFCORE_RESPONSE_1:ANY_REQUEST:ANY_RESPONSE</b></dt> 

</dl>
<p>The average latency for the request(s) is obtained by dividing the counts of <b>OFFCORE_RESPONSE_0</b> by the count of <b>OFFCORE_RESPONSE_1</b>. The ratio is expressed in core cycles.</p>
 <h2>AUTHORS</h2>
<pre>Stephane Eranian &lt;eranian@gmail.com&gt;</pre>

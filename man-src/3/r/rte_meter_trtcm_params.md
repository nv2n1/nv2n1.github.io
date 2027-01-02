---
title: "rte_meter_trtcm_params(3)"
name: "rte_meter_trtcm_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_meter_trtcm_params/"
description: "rte_meter_trtcm_params"
---

<p>rte_meter_trtcm_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_meter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t cir uint64_t pir uint64_t cbs uint64_t pbs</p><h2>Detailed Description</h2>
<p>trTCM parameters per metered traffic flow. The CIR, PIR, CBS and PBS parameters only count bytes of IP packets and do not include link specific headers. PIR has to be greater than or equal to CIR. Both CBS or EBS have to be greater than zero.</p>
<p>Definition at line <b>50</b> of file <b>rte_meter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t cir</h3>
<p>Committed Information Rate (CIR). Measured in bytes per second.</p>
<p>Definition at line <b>51</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t pir</h3>
<p>Peak Information Rate (PIR). Measured in bytes per second.</p>
<p>Definition at line <b>52</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t cbs</h3>
<p>Committed Burst Size (CBS). Measured in bytes.</p>
<p>Definition at line <b>53</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t pbs</h3>
<p>Peak Burst Size (PBS). Measured in bytes.</p>
<p>Definition at line <b>54</b> of file <b>rte_meter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

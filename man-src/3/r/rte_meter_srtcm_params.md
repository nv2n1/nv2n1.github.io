---
title: "rte_meter_srtcm_params(3)"
name: "rte_meter_srtcm_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_meter_srtcm_params/"
description: "rte_meter_srtcm_params"
---

<p>rte_meter_srtcm_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_meter.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t cir uint64_t cbs uint64_t ebs</p><h2>Detailed Description</h2>
<p>srTCM parameters per metered traffic flow. The CIR, CBS and EBS parameters only count bytes of IP packets and do not include link specific headers. At least one of the CBS or EBS parameters has to be greater than zero.</p>
<p>Definition at line <b>41</b> of file <b>rte_meter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t cir</h3>
<p>Committed Information Rate (CIR). Measured in bytes per second.</p>
<p>Definition at line <b>42</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t cbs</h3>
<p>Committed Burst Size (CBS). Measured in bytes.</p>
<p>Definition at line <b>43</b> of file <b>rte_meter.h</b>.</p> <h3>uint64_t ebs</h3>
<p>Excess Burst Size (EBS). Measured in bytes.</p>
<p>Definition at line <b>44</b> of file <b>rte_meter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

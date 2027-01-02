---
title: "rte_meter_trtcm_rfc4115_color_blind_check(3)"
name: "rte_meter_trtcm_rfc4115_color_blind_check"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_meter_trtcm_rfc4115_color_blind_check/"
description: "rte_meter.h"
---

<p>rte_meter.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_meter_srtcm_params struct rte_meter_trtcm_params struct rte_meter_trtcm_rfc4115_params struct rte_meter_trtcm struct rte_meter_trtcm_rfc4115</p><h3>Enumerations</h3><p>enum rte_color { RTE_COLOR_GREEN = 0, RTE_COLOR_YELLOW, RTE_COLOR_RED, RTE_COLORS }</p><h3>Functions</h3><pre><code>int rte_meter_srtcm_profile_config (struct rte_meter_srtcm_profile *p, struct rte_meter_srtcm_params *params)
int rte_meter_trtcm_profile_config (struct rte_meter_trtcm_profile *p, struct rte_meter_trtcm_params *params)
int rte_meter_trtcm_rfc4115_profile_config (struct rte_meter_trtcm_rfc4115_profile *p, struct rte_meter_trtcm_rfc4115_params *params)
int rte_meter_srtcm_config (struct rte_meter_srtcm *m, struct rte_meter_srtcm_profile *p)
int rte_meter_trtcm_config (struct rte_meter_trtcm *m, struct rte_meter_trtcm_profile *p)
int rte_meter_trtcm_rfc4115_config (struct rte_meter_trtcm_rfc4115 *m, struct rte_meter_trtcm_rfc4115_profile *p)
static enum rte_color rte_meter_srtcm_color_blind_check (struct rte_meter_srtcm *m, struct rte_meter_srtcm_profile *p, uint64_t time, uint32_t pkt_len)
static enum rte_color rte_meter_srtcm_color_aware_check (struct rte_meter_srtcm *m, struct rte_meter_srtcm_profile *p, uint64_t time, uint32_t pkt_len, enum rte_color pkt_color)
static enum rte_color rte_meter_trtcm_color_blind_check (struct rte_meter_trtcm *m, struct rte_meter_trtcm_profile *p, uint64_t time, uint32_t pkt_len)
static enum rte_color rte_meter_trtcm_color_aware_check (struct rte_meter_trtcm *m, struct rte_meter_trtcm_profile *p, uint64_t time, uint32_t pkt_len, enum rte_color pkt_color)
static enum rte_color rte_meter_trtcm_rfc4115_color_blind_check (struct rte_meter_trtcm_rfc4115 *m, struct rte_meter_trtcm_rfc4115_profile *p, uint64_t time, uint32_t pkt_len)
static enum rte_color rte_meter_trtcm_rfc4115_color_aware_check (struct rte_meter_trtcm_rfc4115 *m, struct rte_meter_trtcm_rfc4115_profile *p, uint64_t time, uint32_t pkt_len, enum rte_color pkt_color)</code></pre><h2>Detailed Description</h2>
<p>RTE Traffic Metering</p>

<p>Traffic metering algorithms:</p>
<dl> 
<dt>1.</dt> 
<dd>Single Rate Three Color Marker (srTCM): defined by IETF RFC 2697</dd> 
<dt>2.</dt> 
<dd>Two Rate Three Color Marker (trTCM): defined by IETF RFC 2698</dd> 
<dt>3.</dt> 
<dd>Two Rate Three Color Marker (trTCM): defined by IETF RFC 4115</dd>
</dl>
<p>Definition in file <b>rte_meter.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_color</b></h3>
<p>Color</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_COLOR_GREEN </i></b></dt> 
<dd>Green</dd> 
<dt><b><i>RTE_COLOR_YELLOW </i></b></dt> 
<dd>Yellow</dd> 
<dt><b><i>RTE_COLOR_RED </i></b></dt> 
<dd>Red</dd> 
<dt><b><i>RTE_COLORS </i></b></dt> 
<dd>Number of colors</dd>
</dl>
<p>Definition at line <b>31</b> of file <b>rte_meter.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_meter_srtcm_profile_config (struct rte_meter_srtcm_profile * p, struct <b>rte_meter_srtcm_params</b> * params)</h3>
<p>srTCM profile configuration</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pointer to pre-allocated srTCM profile data structure
<br/>
<i>params</i> srTCM profile parameters</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_meter_trtcm_profile_config (struct rte_meter_trtcm_profile * p, struct <b>rte_meter_trtcm_params</b> * params)</h3>
<p>trTCM profile configuration</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pointer to pre-allocated trTCM profile data structure
<br/>
<i>params</i> trTCM profile parameters</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_meter_trtcm_rfc4115_profile_config (struct rte_meter_trtcm_rfc4115_profile * p, struct <b>rte_meter_trtcm_rfc4115_params</b> * params)</h3>
<p>trTCM RFC 4115 profile configuration</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pointer to pre-allocated trTCM profile data structure
<br/>
<i>params</i> trTCM profile parameters</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_meter_srtcm_config (struct rte_meter_srtcm * m, struct rte_meter_srtcm_profile * p)</h3>
<p>srTCM configuration per metered traffic flow</p>

<p><b>Parameters</b></p>
<p><i>m</i> Pointer to pre-allocated srTCM data structure
<br/>
<i>p</i> srTCM profile. Needs to be valid.</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_meter_trtcm_config (struct <b>rte_meter_trtcm</b> * m, struct rte_meter_trtcm_profile * p)</h3>
<p>trTCM configuration per metered traffic flow</p>

<p><b>Parameters</b></p>
<p><i>m</i> Pointer to pre-allocated trTCM data structure
<br/>
<i>p</i> trTCM profile. Needs to be valid.</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_meter_trtcm_rfc4115_config (struct <b>rte_meter_trtcm_rfc4115</b> * m, struct rte_meter_trtcm_rfc4115_profile * p)</h3>
<p>trTCM RFC 4115 configuration per metered traffic flow</p>

<p><b>Parameters</b></p>
<p><i>m</i> Pointer to pre-allocated trTCM data structure
<br/>
<i>p</i> trTCM profile. Needs to be valid.</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>enum <b>rte_color</b> rte_meter_srtcm_color_blind_check (struct rte_meter_srtcm * m, struct rte_meter_srtcm_profile * p, uint64_t time, uint32_t pkt_len) [inline], [static]</h3>
<p>srTCM color blind traffic metering</p>

<p><b>Parameters</b></p>
<p><i>m</i> Handle to srTCM instance
<br/>
<i>p</i> srTCM profile specified at srTCM object creation time
<br/>
<i>time</i> Current CPU time stamp (measured in CPU cycles)
<br/>
<i>pkt_len</i> Length of the current IP packet (measured in bytes)</p>
<p><b>Returns</b></p>
<p>Color assigned to the current IP packet</p>
<p>Definition at line <b>396</b> of file <b>rte_meter.h</b>.</p> <h3>enum <b>rte_color</b> rte_meter_srtcm_color_aware_check (struct rte_meter_srtcm * m, struct rte_meter_srtcm_profile * p, uint64_t time, uint32_t pkt_len, enum <b>rte_color</b> pkt_color) [inline], [static]</h3>
<p>srTCM color aware traffic metering</p>

<p><b>Parameters</b></p>
<p><i>m</i> Handle to srTCM instance
<br/>
<i>p</i> srTCM profile specified at srTCM object creation time
<br/>
<i>time</i> Current CPU time stamp (measured in CPU cycles)
<br/>
<i>pkt_len</i> Length of the current IP packet (measured in bytes)
<br/>
<i>pkt_color</i> Input color of the current IP packet</p>
<p><b>Returns</b></p>
<p>Color assigned to the current IP packet</p>
<p>Definition at line <b>437</b> of file <b>rte_meter.h</b>.</p> <h3>enum <b>rte_color</b> rte_meter_trtcm_color_blind_check (struct <b>rte_meter_trtcm</b> * m, struct rte_meter_trtcm_profile * p, uint64_t time, uint32_t pkt_len) [inline], [static]</h3>
<p>trTCM color blind traffic metering</p>

<p><b>Parameters</b></p>
<p><i>m</i> Handle to trTCM instance
<br/>
<i>p</i> trTCM profile specified at trTCM object creation time
<br/>
<i>time</i> Current CPU time stamp (measured in CPU cycles)
<br/>
<i>pkt_len</i> Length of the current IP packet (measured in bytes)</p>
<p><b>Returns</b></p>
<p>Color assigned to the current IP packet</p>
<p>Definition at line <b>479</b> of file <b>rte_meter.h</b>.</p> <h3>enum <b>rte_color</b> rte_meter_trtcm_color_aware_check (struct <b>rte_meter_trtcm</b> * m, struct rte_meter_trtcm_profile * p, uint64_t time, uint32_t pkt_len, enum <b>rte_color</b> pkt_color) [inline], [static]</h3>
<p>trTCM color aware traffic metering</p>

<p><b>Parameters</b></p>
<p><i>m</i> Handle to trTCM instance
<br/>
<i>p</i> trTCM profile specified at trTCM object creation time
<br/>
<i>time</i> Current CPU time stamp (measured in CPU cycles)
<br/>
<i>pkt_len</i> Length of the current IP packet (measured in bytes)
<br/>
<i>pkt_color</i> Input color of the current IP packet</p>
<p><b>Returns</b></p>
<p>Color assigned to the current IP packet</p>
<p>Definition at line <b>521</b> of file <b>rte_meter.h</b>.</p> <h3>enum <b>rte_color</b> rte_meter_trtcm_rfc4115_color_blind_check (struct <b>rte_meter_trtcm_rfc4115</b> * m, struct rte_meter_trtcm_rfc4115_profile * p, uint64_t time, uint32_t pkt_len) [inline], [static]</h3>
<p>trTCM RFC4115 color blind traffic metering</p>

<p><b>Parameters</b></p>
<p><i>m</i> Handle to trTCM instance
<br/>
<i>p</i> trTCM profile specified at trTCM object creation time
<br/>
<i>time</i> Current CPU time stamp (measured in CPU cycles)
<br/>
<i>pkt_len</i> Length of the current IP packet (measured in bytes)</p>
<p><b>Returns</b></p>
<p>Color assigned to the current IP packet</p>
<p>Definition at line <b>564</b> of file <b>rte_meter.h</b>.</p> <h3>enum <b>rte_color</b> rte_meter_trtcm_rfc4115_color_aware_check (struct <b>rte_meter_trtcm_rfc4115</b> * m, struct rte_meter_trtcm_rfc4115_profile * p, uint64_t time, uint32_t pkt_len, enum <b>rte_color</b> pkt_color) [inline], [static]</h3>
<p>trTCM RFC4115 color aware traffic metering</p>

<p><b>Parameters</b></p>
<p><i>m</i> Handle to trTCM instance
<br/>
<i>p</i> trTCM profile specified at trTCM object creation time
<br/>
<i>time</i> Current CPU time stamp (measured in CPU cycles)
<br/>
<i>pkt_len</i> Length of the current IP packet (measured in bytes)
<br/>
<i>pkt_color</i> Input color of the current IP packet</p>
<p><b>Returns</b></p>
<p>Color assigned to the current IP packet</p>
<p>Definition at line <b>607</b> of file <b>rte_meter.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

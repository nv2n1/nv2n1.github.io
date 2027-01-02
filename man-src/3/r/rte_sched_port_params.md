---
title: "rte_sched_port_params(3)"
name: "rte_sched_port_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_sched_port_params/"
description: "rte_sched_port_params"
---

<p>rte_sched_port_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_sched.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name int socket uint64_t rate uint32_t mtu uint32_t frame_overhead uint32_t n_subports_per_port struct rte_sched_subport_profile_params * subport_profiles uint32_t n_subport_profiles uint32_t n_max_subport_profiles uint32_t n_pipes_per_subport</p><h2>Detailed Description</h2>
<p>Port configuration parameters.</p>
<p>Definition at line <b>270</b> of file <b>rte_sched.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Name of the port to be associated</p>
<p>Definition at line <b>272</b> of file <b>rte_sched.h</b>.</p> <h3>int socket</h3>
<p>CPU socket ID</p>
<p>Definition at line <b>275</b> of file <b>rte_sched.h</b>.</p> <h3>uint64_t rate</h3>
<p>Output port rate (measured in bytes per second)</p>
<p>Definition at line <b>278</b> of file <b>rte_sched.h</b>.</p> <h3>uint32_t mtu</h3>
<p>Maximum Ethernet frame size (measured in bytes). Should not include the framing overhead.</p>
<p>Definition at line <b>283</b> of file <b>rte_sched.h</b>.</p> <h3>uint32_t frame_overhead</h3>
<p>Framing overhead per packet (measured in bytes)</p>
<p>Definition at line <b>286</b> of file <b>rte_sched.h</b>.</p> <h3>uint32_t n_subports_per_port</h3>
<p>Number of subports</p>
<p>Definition at line <b>289</b> of file <b>rte_sched.h</b>.</p> <h3>struct rte_sched_subport_profile_params* subport_profiles</h3>
<p>subport profile table. Every pipe is configured using one of the profiles from this table.</p>
<p>Definition at line <b>294</b> of file <b>rte_sched.h</b>.</p> <h3>uint32_t n_subport_profiles</h3>
<p>Profiles in the pipe profile table</p>
<p>Definition at line <b>297</b> of file <b>rte_sched.h</b>.</p> <h3>uint32_t n_max_subport_profiles</h3>
<p>Max allowed profiles in the pipe profile table</p>
<p>Definition at line <b>300</b> of file <b>rte_sched.h</b>.</p> <h3>uint32_t n_pipes_per_subport</h3>
<p>Maximum number of subport pipes. This parameter is used to reserve a fixed number of bits in struct rte_mbuf::sched.queue_id for the pipe_id for all the subports of the same port.</p>
<p>Definition at line <b>307</b> of file <b>rte_sched.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

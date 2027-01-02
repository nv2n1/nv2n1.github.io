---
title: "rte_power_check_env_supported(3)"
name: "rte_power_check_env_supported"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_power_check_env_supported/"
description: "rte_power_cpufreq.h"
---

<p>rte_power_cpufreq.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_log.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_power_core_capabilities</p><h3>Functions</h3><pre><code>int rte_power_check_env_supported (enum power_management_env env)
int rte_power_set_env (enum power_management_env env)
void rte_power_unset_env (void)
enum power_management_env rte_power_get_env (void)
int rte_power_init (unsigned int lcore_id)
int rte_power_exit (unsigned int lcore_id)
uint32_t rte_power_freqs (unsigned int lcore_id, uint32_t *freqs, uint32_t num)
uint32_t rte_power_get_freq (unsigned int lcore_id)
uint32_t rte_power_set_freq (unsigned int lcore_id, uint32_t index)
int rte_power_freq_up (unsigned int lcore_id)
int rte_power_freq_down (unsigned int lcore_id)
int rte_power_freq_max (unsigned int lcore_id)
int rte_power_freq_min (unsigned int lcore_id)
int rte_power_turbo_status (unsigned int lcore_id)
int rte_power_freq_enable_turbo (unsigned int lcore_id)
int rte_power_freq_disable_turbo (unsigned int lcore_id)
int rte_power_get_capabilities (unsigned int lcore_id, struct rte_power_core_capabilities *caps)</code></pre><h2>Detailed Description</h2>
<p>CPU Frequency Management</p>
<p>Definition in file <b>rte_power_cpufreq.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_power_check_env_supported (enum power_management_env env)</h3>
<p>Check if a specific power management environment type is supported on a currently running system.</p>

<p><b>Parameters</b></p>
<p><i>env</i> The environment type to check support for.</p>
<p><b>Returns</b></p> <ul> <li>1 if supported</li> <li>0 if unsupported</li> <li>-1 if error, with rte_errno indicating reason for error.</li>
</ul> <h3>int rte_power_set_env (enum power_management_env env)</h3>
<p>Set the default power management implementation. If this is not called prior to <b>rte_power_init()</b>, then auto-detect of the environment will take place. It is thread safe. New env can be set only in uninitialized state (thus rte_power_unset_env must be called if different env was already set).</p>

<p><b>Parameters</b></p>
<p><i>env</i> env. The environment in which to initialise Power Management for.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>void rte_power_unset_env (void )</h3>
<p>Unset the global environment configuration. This can only be called after all threads have completed.</p> <h3>enum power_management_env rte_power_get_env (void )</h3>
<p>Get the default power management implementation.</p>

<p><b>Returns</b></p>
<p>power_management_env The configured environment.</p> <h3>int rte_power_init (unsigned int lcore_id)</h3>
<p>Initialize power management for a specific lcore. If <b>rte_power_set_env()</b> has not been called then an auto-detect of the environment will start and initialise the corresponding resources.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_exit (unsigned int lcore_id)</h3>
<p>Exit power management on a specific lcore. This will call the environment dependent exit function.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>uint32_t rte_power_freqs (unsigned int lcore_id, uint32_t * freqs, uint32_t num)</h3>
<p>Get the available frequencies of a specific lcore. Function pointer definition. Review each environments specific documentation for usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.
<br/>
<i>freqs</i> The buffer array to save the frequencies.
<br/>
<i>num</i> The number of frequencies to get.</p>
<p><b>Returns</b></p>
<p>The number of available frequencies.</p> <h3>uint32_t rte_power_get_freq (unsigned int lcore_id)</h3>
<p>Return the current index of available frequencies of a specific lcore. Function pointer definition. Review each environments specific documentation for usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p>
<p>The current index of available frequencies.</p> <h3>uint32_t rte_power_set_freq (unsigned int lcore_id, uint32_t index)</h3>
<p>Set the new frequency for a specific lcore by indicating the index of available frequencies. Function pointer definition. Review each environments specific documentation for usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.
<br/>
<i>index</i> The index of available frequencies.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_freq_up (unsigned int lcore_id)</h3>
<p>Scale up the frequency of a specific lcore according to the available frequencies. Review each environments specific documentation for usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_freq_down (unsigned int lcore_id)</h3>
<p>Scale down the frequency of a specific lcore according to the available frequencies. Review each environments specific documentation for usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_freq_max (unsigned int lcore_id)</h3>
<p>Scale up the frequency of a specific lcore to the highest according to the available frequencies. Review each environments specific documentation for usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_freq_min (unsigned int lcore_id)</h3>
<p>Scale down the frequency of a specific lcore to the lowest according to the available frequencies. Review each environments specific documentation for usage..</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_turbo_status (unsigned int lcore_id)</h3>
<p>Query the Turbo Boost status of a specific lcore. Review each environments specific documentation for usage..</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>1 turbo boost enabled.</li> <li>0 turbo boost disabled.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_freq_enable_turbo (unsigned int lcore_id)</h3>
<p>Enable Turbo Boost for this lcore. Review each environments specific documentation for usage..</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_freq_disable_turbo (unsigned int lcore_id)</h3>
<p>Disable Turbo Boost for this lcore. Review each environments specific documentation for usage..</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_get_capabilities (unsigned int lcore_id, struct <b>rte_power_core_capabilities</b> * caps)</h3>
<p>Returns power capabilities for a specific lcore. Function pointer definition. Review each environments specific documentation for usage.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> lcore id.
<br/>
<i>caps</i> pointer to <b>rte_power_core_capabilities</b> object.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

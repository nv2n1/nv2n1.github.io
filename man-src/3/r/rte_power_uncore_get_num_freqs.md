---
title: "rte_power_uncore_get_num_freqs(3)"
name: "rte_power_uncore_get_num_freqs"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_power_uncore_get_num_freqs/"
description: "rte_power_uncore.h"
---

<p>rte_power_uncore.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_common.h&gt;</code></pre><h3>Functions</h3><pre><code>__rte_experimental int rte_power_set_uncore_env (enum rte_uncore_power_mgmt_env env)
__rte_experimental void rte_power_unset_uncore_env (void)
__rte_experimental enum rte_uncore_power_mgmt_env rte_power_get_uncore_env (void)
int rte_power_uncore_init (unsigned int pkg, unsigned int die)
int rte_power_uncore_exit (unsigned int pkg, unsigned int die)
uint32_t rte_power_get_uncore_freq (unsigned int pkg, unsigned int die)
int rte_power_set_uncore_freq (unsigned int pkg, unsigned int die, uint32_t index)
int rte_power_uncore_freq_max (unsigned int pkg, unsigned int die)
int rte_power_uncore_freq_min (unsigned int pkg, unsigned int die)
__rte_experimental int rte_power_uncore_freqs (unsigned int pkg, unsigned int die, uint32_t *freqs, uint32_t num)
int rte_power_uncore_get_num_freqs (unsigned int pkg, unsigned int die)
unsigned int rte_power_uncore_get_num_pkgs (void)
unsigned int rte_power_uncore_get_num_dies (unsigned int pkg)</code></pre><h2>Detailed Description</h2>
<p>Uncore Frequency Management</p>
<p>Definition in file <b>rte_power_uncore.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_power_set_uncore_env (enum rte_uncore_power_mgmt_env env)</h3>
<p>Set the default uncore power management implementation. This has to be called prior to calling any other rte_power_uncore_*() API. It is thread safe. New env can be set only in uninitialized state. rte_power_unset_uncore_env must be called if different env was already set.</p>

<p><b>Parameters</b></p>
<p><i>env</i> env. The environment in which to initialise Uncore Power Management for.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>__rte_experimental void rte_power_unset_uncore_env (void )</h3>
<p>Unset the global uncore environment configuration. This can only be called after all threads have completed.</p> <h3>__rte_experimental enum rte_uncore_power_mgmt_env rte_power_get_uncore_env (void )</h3>
<p>Get the default uncore power management implementation.</p>

<p><b>Returns</b></p>
<p>power_management_env The configured environment.</p> <h3>int rte_power_uncore_init (unsigned int pkg, unsigned int die)</h3>
<p>Initialize uncore frequency management for specific die on a package. It will get the available frequencies and prepare to set new die frequencies.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_uncore_exit (unsigned int pkg, unsigned int die)</h3>
<p>Exit uncore frequency management on a specific die on a package. It will restore uncore min and* max values to previous values before initialization of API.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.</p>
<p><b>Returns</b></p> <ul> <li>0 on success.</li> <li>Negative on error.</li>
</ul> <h3>uint32_t rte_power_get_uncore_freq (unsigned int pkg, unsigned int die)</h3>
<p>Return the current index of available frequencies of a specific die on a package. It should be protected outside of this function for threadsafe.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.</p>
<p><b>Returns</b></p>
<p>The current index of available frequencies. If error, it will return 'RTE_POWER_INVALID_FREQ_INDEX = (~0)'.</p> <h3>int rte_power_set_uncore_freq (unsigned int pkg, unsigned int die, uint32_t index)</h3>
<p>Set minimum and maximum uncore frequency for specified die on a package to specified index value. It should be protected outside of this function for threadsafe.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.
<br/>
<i>index</i> The index of available frequencies.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_uncore_freq_max (unsigned int pkg, unsigned int die)</h3>
<p>Set minimum and maximum uncore frequency for specified die on a package to maximum value according to the available frequencies. It should be protected outside of this function for threadsafe.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_uncore_freq_min (unsigned int pkg, unsigned int die)</h3>
<p>Set minimum and maximum uncore frequency for specified die on a package to minimum value according to the available frequencies. It should be protected outside of this function for threadsafe.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.</p>
<p><b>Returns</b></p> <ul> <li>1 on success with frequency changed.</li> <li>0 on success without frequency changed.</li> <li>Negative on error.</li>
</ul> <h3>__rte_experimental int rte_power_uncore_freqs (unsigned int pkg, unsigned int die, uint32_t * freqs, uint32_t num)</h3>
<p>Return the list of available frequencies in the index array.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.
<br/>
<i>freqs</i> The buffer array to save the frequencies.
<br/>
<i>num</i> The number of frequencies to get.</p>
<p><b>Returns</b></p> <ul> <li>The number of available index's in frequency array.</li> <li>Negative on error.</li>
</ul> <h3>int rte_power_uncore_get_num_freqs (unsigned int pkg, unsigned int die)</h3>
<p>Return the list length of available frequencies in the index array.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.
<br/>
<i>die</i> Die number. Each package can have several dies connected together via the uncore mesh.</p>
<p><b>Returns</b></p> <ul> <li>The number of available index's in frequency array.</li> <li>Negative on error.</li>
</ul> <h3>unsigned int rte_power_uncore_get_num_pkgs (void )</h3>
<p>Return the number of packages (CPUs) on a system by parsing the uncore sysfs directory.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Returns</b></p> <ul> <li>Zero on error.</li> <li>Number of package on system on success.</li>
</ul> <h3>unsigned int rte_power_uncore_get_num_dies (unsigned int pkg)</h3>
<p>Return the number of dies for pakckages (CPUs) specified from parsing the uncore sysfs directory.</p>

<p>This function should NOT be called in the fast path.</p>

<p><b>Parameters</b></p>
<p><i>pkg</i> Package number. Each physical CPU in a system is referred to as a package.</p>
<p><b>Returns</b></p> <ul> <li>Zero on error.</li> <li>Number of dies for package on sucecss.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>

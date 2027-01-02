---
title: "pmemblk_ctl_exec(3)"
name: "pmemblk_ctl_exec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmemblk_ctl_exec/"
description: "pmemblk_ctl_get()(DEPRECATED), pmemblk_ctl_set()(DEPRECATED), pmemblk_ctl_exec()(DEPRECATED) – Query and modify libpmemblk internal behavior (EXPERIMENTAL)"
---

<p><b>pmemblk_ctl_get</b>()(DEPRECATED), <b>pmemblk_ctl_set</b>()(DEPRECATED), <b>pmemblk_ctl_exec</b>()(DEPRECATED) - Query and modify libpmemblk internal behavior (EXPERIMENTAL)</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;libpmemblk.h&gt;
int pmemblk_ctl_get(PMEMblkpool *pbp, const char *name, void *arg); (EXPERIMENTAL)
int pmemblk_ctl_set(PMEMblkpool *pbp, const char *name, void *arg); (EXPERIMENTAL)
int pmemblk_ctl_exec(PMEMblkpool *pbp, const char *name, void *arg); (EXPERIMENTAL)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>pmemblk_ctl_get</b>(), <b>pmemblk_ctl_set</b>() and <b>pmemblk_ctl_exec</b>() functions provide a uniform interface for querying and modifying the internal behavior of <b>libpmemblk</b>(7) through the control (CTL) namespace.</p>
<p>The <i>name</i> argument specifies an entry point as defined in the CTL namespace specification. The entry point description specifies whether the extra <i>arg</i> is required. Those two parameters together create a CTL query. The functions and the entry points are thread-safe unless indicated otherwise below. If there are special conditions for calling an entry point, they are explicitly stated in its description. The functions propagate the return value of the entry point. If either <i>name</i> or <i>arg</i> is invalid, -1 is returned.</p>
<p>If the provided ctl query is valid, the CTL functions will always return 0 on success and -1 on failure, unless otherwise specified in the entry point description.</p>
<p>See more in <b>pmem_ctl</b>(5) man page.</p> <h2>CTL NAMESPACE</h2>
<p>prefault.at_create | rw | global | int | int | - | boolean</p>
<p>If set, every page of the pool will be touched and written to when the pool is created, in order to trigger page allocation and minimize the performance impact of pagefaults. Affects only the <b>pmemblk_create</b>() function.</p>
<p>Always returns 0.</p>
<p>prefault.at_open | rw | global | int | int | - | boolean</p>
<p>If set, every page of the pool will be touched and written to when the pool is opened, in order to trigger page allocation and minimize the performance impact of pagefaults. Affects only the <b>pmemblk_open</b>() function.</p>
<p>Always returns 0.</p>
<p>sds.at_create | rw | global | int | int | - | boolean</p>
<p>If set, force-enables or force-disables SDS feature during pool creation. Affects only the <b>pmemblk_create</b>() function. See <b>pmempool_feature_query</b>(3) for information about SDS (SHUTDOWN_STATE) feature.</p>
<p>Always returns 0.</p>
<p>copy_on_write.at_open | rw | global | int | int | - | boolean</p>
<p>If set, pool is mapped in such a way that modifications don’t reach the underlying medium. From the user’s perspective this means that when the pool is closed all changes are reverted. This feature is not supported for pools located on Device DAX.</p>
<p>Always returns 0.</p> <h2>CTL EXTERNAL CONFIGURATION</h2>
<p>In addition to direct function call, each write entry point can also be set using two alternative methods.</p>
<p>The first method is to load a configuration directly from the <b>PMEMBLK_CONF</b> environment variable.</p>
<p>The second method of loading an external configuration is to set the <b>PMEMBLK_CONF_FILE</b> environment variable to point to a file that contains a sequence of ctl queries.</p>
<p>See more in <b>pmem_ctl</b>(5) man page.</p> <h2>SEE ALSO</h2>
<p><b>libpmemblk</b>(7), <b>pmem_ctl</b>(5) and <b>&lt;https://pmem.io&gt;</b></p>

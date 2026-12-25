---
title: "PR_SET_MM_MAP_SIZE(2)"
name: "pr_set_mm_map_size"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm_map_size/"
description: "PR_SET_MM_MAP, PR_SET_MM_MAP_SIZE – modify kernel memory map descriptor fields"
---

<p>PR_SET_MM_MAP, PR_SET_MM_MAP_SIZE – modify kernel memory map descriptor fields</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, PR_SET_MM_MAP,
          struct prctl_mm_map *map, unsigned long size, 0L);
int prctl(PR_SET_MM, PR_SET_MM_MAP_SIZE, unsigned int *size, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>PR_SET_MM_MAP</b></dt> 
<dd>Provides one-shot access to all the addresses modifyable with <b><a href="/docs/linux/man/2-pr_set_mm/">PR_SET_MM</a></b>(2const) by passing in a <i>struct prctl_mm_map</i> (as defined in <i>&lt;linux/prctl.h&gt;</i>). The <i>size</i> argument should provide the size of the struct.</dd> 
<dt><b>PR_SET_MM_MAP_SIZE</b></dt> 
<dd>Returns (via the <i>size</i> argument) the size of the <i>struct prctl_mm_map</i> the kernel expects. This allows user space to find a compatible struct.</dd>
</dl>
<p>These features are available only if the kernel is built with the <b>CONFIG_CHECKPOINT_RESTORE</b> option enabled.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The third argument is an invalid address.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.18.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_set_mm/">PR_SET_MM</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_start_code/">PR_SET_MM_START_CODE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_end_code/">PR_SET_MM_END_CODE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_start_data/">PR_SET_MM_START_DATA</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_end_data/">PR_SET_MM_END_DATA</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_start_stack/">PR_SET_MM_START_STACK</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_start_brk/">PR_SET_MM_START_BRK</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_brk/">PR_SET_MM_BRK</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_arg_start/">PR_SET_MM_ARG_START</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_arg_end/">PR_SET_MM_ARG_END</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_env_start/">PR_SET_MM_ENV_START</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_env_end/">PR_SET_MM_ENV_END</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm_exe_file/">PR_SET_MM_EXE_FILE</a></b>(2const)</p>

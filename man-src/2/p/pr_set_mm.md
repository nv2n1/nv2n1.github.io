---
title: "PR_SET_MM(2)"
name: "pr_set_mm"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_set_mm/"
description: "PR_SET_MM – modify kernel memory map descriptor fields"
---

<p>PR_SET_MM – modify kernel memory map descriptor fields</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SET_MM, long op, ...);</code></pre><h2>DESCRIPTION</h2>
<p>Modify certain kernel memory map descriptor fields of the calling process. Usually these fields are set by the kernel and dynamic loader (see <b>ld.so</b>(8) for more information) and a regular application should not use this feature. However, there are cases, such as self-modifying programs, where a program might find it useful to change its own memory map.</p>
<p>The calling process must have the <b>CAP_SYS_RESOURCE</b> capability. The value in <i>op</i> is one of the options below.</p>
<dl> 
<dt><b>PR_SET_MM_START_CODE</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_END_CODE</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_START_DATA</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_END_DATA</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_START_STACK</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_START_BRK</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_BRK</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_ARG_START</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_ARG_END</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_ENV_START</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_ENV_END</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_AUXV</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_EXE_FILE</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_MAP</b></dt> 
<dd></dd> 
<dt><b>PR_SET_MM_MAP_SIZE</b></dt> 
<dd></dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is not a valid value.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the <b>CAP_SYS_RESOURCE</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 3.3.</p>
<p>Before Linux 3.10, this feature is available only if the kernel is built with the <b>CONFIG_CHECKPOINT_RESTORE</b> option enabled.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b>PR_SET_MM_START_CODE</b>(2const), <b>PR_SET_MM_END_CODE</b>(2const), <b>PR_SET_MM_START_DATA</b>(2const), <b>PR_SET_MM_END_DATA</b>(2const), <b>PR_SET_MM_START_STACK</b>(2const), <b>PR_SET_MM_START_BRK</b>(2const), <b>PR_SET_MM_BRK</b>(2const), <b>PR_SET_MM_ARG_START</b>(2const), <b>PR_SET_MM_ARG_END</b>(2const), <b>PR_SET_MM_ENV_START</b>(2const), <b>PR_SET_MM_ENV_END</b>(2const), <b>PR_SET_MM_EXE_FILE</b>(2const), <b>PR_SET_MM_MAP</b>(2const), <b>PR_SET_MM_MAP_SIZE</b>(2const)</p>

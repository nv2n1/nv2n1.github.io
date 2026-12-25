---
title: "PR_SVE_SET_VL(2)"
name: "pr_sve_set_vl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_sve_set_vl/"
description: "pr_sve_set_vl – set the thread's SVE vector length"
---

<p>PR_SVE_SET_VL – set the thread's SVE vector length</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_SVE_SET_VL, unsigned long val);</code></pre><h2>DESCRIPTION</h2>
<p>Configure the thread's SVE vector length, as specified by <i>val</i>.</p>
<p>The bits of <i>val</i> corresponding to <b>PR_SVE_VL_LEN_MASK</b> must be set to the desired vector length in bytes. This is interpreted as an upper bound: the kernel will select the greatest available vector length that does not exceed the value specified. In particular, specifying <b>SVE_VL_MAX</b> (defined in <i>&lt;asm/sigcontext.h&gt;)</i> for the <b>PR_SVE_VL_LEN_MASK</b> bits requests the maximum supported vector length.</p>
<p>In addition, the other bits of <i>val</i> must be set to one of the following combinations of flags:</p>
<dl> 
<dt><b>0L</b></dt> 
<dd>Perform the change immediately. At the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) in the thread, the vector length will be reset to the value configured in <i>/proc/sys/abi/sve_default_vector_length</i>.</dd> 
<dt><b>PR_SVE_VL_INHERIT</b></dt> 
<dd>Perform the change immediately. Subsequent <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) calls will preserve the new vector length.</dd> 
<dt><b>PR_SVE_SET_VL_ONEXEC</b></dt> 
<dd>Defer the change, so that it is performed at the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) in the thread. Further <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) calls will reset the vector length to the value configured in <i>/proc/sys/abi/sve_default_vector_length</i>.</dd> 
<dt><b>PR_SVE_SET_VL_ONEXEC | PR_SVE_VL_INHERIT</b></dt> 
<dd>Defer the change, so that it is performed at the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) in the thread. Further <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) calls will preserve the new vector length.</dd>
</dl>
<p>In all cases, any previously pending deferred change is canceled.</p>
<p>On success, a nonnegative value is returned that describes the <i>selected</i> configuration. If <b>PR_SVE_SET_VL_ONEXEC</b> was included in <i>val</i>, then the configuration described by the return value will take effect at the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2). Otherwise, the configuration is already in effect when the <b>PR_SVE_SET_VL</b> call returns. In either case, the value is encoded in the same way as the return value of <b>PR_SVE_GET_VL</b>. Note that there is no explicit flag in the return value corresponding to <b>PR_SVE_SET_VL_ONEXEC</b>.</p>
<p>The configuration (including any pending deferred change) is inherited across <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>PR_SVE_SET_VL</b> returns the nonnegative value described above. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>SVE is not available on this platform.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The value in the bits of <i>val</i> corresponding to <b>PR_SVE_VL_LEN_MASK</b> is outside the range [<b>SVE_VL_MIN</b>, <b>SVE_VL_MAX</b>] or is not a multiple of 16.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The other bits of <i>val</i> are invalid or unsupported.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/proc/sys/abi/sve_default_vector_length</i></dt> 

</dl> <h2>STANDARDS</h2>
<p>Linux. arm64 only.</p> <h2>HISTORY</h2>
<p>Linux 4.15 (arm64).</p> <h2>CAVEATS</h2>
<p>Because the compiler or run-time environment may be using SVE, using this call without the <b>PR_SVE_SET_VL_ONEXEC</b> flag may crash the calling process. The conditions for using it safely are complex and system-dependent. Don't use it unless you really know what you are doing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-pr_sve_get_vl/">PR_SVE_GET_VL</a></b>(2const)</p>
<p>For more information, see the kernel source file <i>Documentation/arch/arm64/sve.rst</i>.</p>

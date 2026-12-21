---

title: "prctl(2)"
name: "prctl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-prctl/"
description: "prctl – operations on a process or thread"
---

<p>prctl – operations on a process or thread</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(int op, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>prctl</b>() manipulates various aspects of the behavior of the calling thread or process.</p>
<p><b>prctl</b>() is called with a first argument describing what to do, and further arguments with a significance depending on the first one. The first argument can be:</p>
<dl> 
<dt><b>PR_CAP_AMBIENT</b></dt> 
 
<dt><b>PR_CAPBSET_READ</b></dt> 
 
<dt><b>PR_CAPBSET_DROP</b></dt> 
 
<dt><b>PR_SET_CHILD_SUBREAPER</b></dt> 
 
<dt><b>PR_GET_CHILD_SUBREAPER</b></dt> 
 
<dt><b>PR_SET_DUMPABLE</b></dt> 
 
<dt><b>PR_GET_DUMPABLE</b></dt> 
 
<dt><b>PR_SET_ENDIAN</b></dt> 
 
<dt><b>PR_GET_ENDIAN</b></dt> 
 
<dt><b>PR_SET_FP_MODE</b></dt> 
 
<dt><b>PR_GET_FP_MODE</b></dt> 
 
<dt><b>PR_SET_FPEMU</b></dt> 
 
<dt><b>PR_GET_FPEMU</b></dt> 
 
<dt><b>PR_SET_FPEXC</b></dt> 
 
<dt><b>PR_GET_FPEXC</b></dt> 
 
<dt><b>PR_SET_IO_FLUSHER</b></dt> 
 
<dt><b>PR_GET_IO_FLUSHER</b></dt> 
 
<dt><b>PR_SET_KEEPCAPS</b></dt> 
 
<dt><b>PR_GET_KEEPCAPS</b></dt> 
 
<dt><b>PR_MCE_KILL</b></dt> 
 
<dt><b>PR_MCE_KILL_GET</b></dt> 
 
<dt><b>PR_SET_MM</b></dt> 
 
<dt><b>PR_SET_VMA</b></dt> 
 
<dt><b>PR_MPX_ENABLE_MANAGEMENT</b></dt> 
 
<dt><b>PR_MPX_DISABLE_MANAGEMENT</b></dt> 
 
<dt><b>PR_SET_NAME</b></dt> 
 
<dt><b>PR_GET_NAME</b></dt> 
 
<dt><b>PR_SET_NO_NEW_PRIVS</b></dt> 
 
<dt><b>PR_GET_NO_NEW_PRIVS</b></dt> 
 
<dt><b>PR_PAC_RESET_KEYS</b></dt> 
 
<dt><b>PR_SET_PDEATHSIG</b></dt> 
 
<dt><b>PR_GET_PDEATHSIG</b></dt> 
 
<dt><b>PR_SET_PTRACER</b></dt> 
 
<dt><b>PR_SET_SECCOMP</b></dt> 
 
<dt><b>PR_GET_SECCOMP</b></dt> 
 
<dt><b>PR_SET_SECUREBITS</b></dt> 
 
<dt><b>PR_GET_SECUREBITS</b></dt> 
 
<dt><b>PR_GET_SPECULATION_CTRL</b></dt> 
 
<dt><b>PR_SET_SPECULATION_CTRL</b></dt> 
 
<dt><b>PR_SVE_SET_VL</b></dt> 
 
<dt><b>PR_SVE_GET_VL</b></dt> 
 
<dt><b>PR_SET_SYSCALL_USER_DISPATCH</b></dt> 
 
<dt><b>PR_SET_TAGGED_ADDR_CTRL</b></dt> 
 
<dt><b>PR_GET_TAGGED_ADDR_CTRL</b></dt> 
 
<dt><b>PR_TASK_PERF_EVENTS_DISABLE</b></dt> 
 
<dt><b>PR_TASK_PERF_EVENTS_ENABLE</b></dt> 
 
<dt><b>PR_SET_THP_DISABLE</b></dt> 
 
<dt><b>PR_GET_THP_DISABLE</b></dt> 
 
<dt><b>PR_GET_TID_ADDRESS</b></dt> 
 
<dt><b>PR_SET_TIMERSLACK</b></dt> 
 
<dt><b>PR_GET_TIMERSLACK</b></dt> 
 
<dt><b>PR_SET_TIMING</b></dt> 
 
<dt><b>PR_GET_TIMING</b></dt> 
 
<dt><b>PR_SET_TSC</b></dt> 
 
<dt><b>PR_GET_TSC</b></dt> 
 
<dt><b>PR_SET_UNALIGN</b></dt> 
 
<dt><b>PR_GET_UNALIGN</b></dt> 
 
<dt><b>PR_GET_AUXV</b></dt> 
 
<dt><b>PR_SET_MDWE</b></dt> 
 
<dt><b>PR_GET_MDWE</b></dt> 
 
<dt><b>PR_RISCV_SET_ICACHE_FLUSH_CTX</b></dt> 
 
<dt><b>PR_FUTEX_HASH</b></dt> 

</dl> <h2>RETURN VALUE</h2>
<p>On success, a nonnegative value is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The value of <i>op</i> is not recognized, or not supported on this system.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An unused argument is nonzero.</dd>
</dl> <h2>VERSIONS</h2>
<p>IRIX has a <b>prctl</b>() system call (also introduced in Linux 2.1.44 as irix_prctl on the MIPS architecture), with prototype</p>

<pre><b>ptrdiff_t prctl(int </b><i>op</i><b>, int </b><i>arg2</i><b>, int </b><i>arg3</i><b>);</b>
</pre><p>and operations to get the maximum number of processes per user, get the maximum number of processors the calling process can use, find out whether a specified process is currently blocked, get or set the maximum stack size, and so on.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.1.57, glibc 2.0.6</p> <h2>CAVEATS</h2>
<p>The prototype of the libc wrapper uses a variadic argument list. This makes it necessary to pass the arguments with the right width. When passing numeric constants, such as 0, use a suffix: <b>0L</b>.</p>
<p>Careless use of some <b>prctl</b>() operations can confuse the user-space run-time environment, so these operations should be used with care.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/2-pr_cap_ambient/">PR_CAP_AMBIENT</a></b>(2const), <b><a href="/docs/linux/man/2-pr_capbset_read/">PR_CAPBSET_READ</a></b>(2const), <b><a href="/docs/linux/man/2-pr_capbset_drop/">PR_CAPBSET_DROP</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_child_subreaper/">PR_SET_CHILD_SUBREAPER</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_child_subreaper/">PR_GET_CHILD_SUBREAPER</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_dumpable/">PR_SET_DUMPABLE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_dumpable/">PR_GET_DUMPABLE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_endian/">PR_SET_ENDIAN</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_endian/">PR_GET_ENDIAN</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_fp_mode/">PR_SET_FP_MODE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_fp_mode/">PR_GET_FP_MODE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_fpemu/">PR_SET_FPEMU</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_fpemu/">PR_GET_FPEMU</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_fpexc/">PR_SET_FPEXC</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_fpexc/">PR_GET_FPEXC</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_io_flusher/">PR_SET_IO_FLUSHER</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_io_flusher/">PR_GET_IO_FLUSHER</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_keepcaps/">PR_SET_KEEPCAPS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_keepcaps/">PR_GET_KEEPCAPS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_mce_kill/">PR_MCE_KILL</a></b>(2const), <b><a href="/docs/linux/man/2-pr_mce_kill_get/">PR_MCE_KILL_GET</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mm/">PR_SET_MM</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_vma/">PR_SET_VMA</a></b>(2const), <b><a href="/docs/linux/man/2-pr_mpx_enable_management/">PR_MPX_ENABLE_MANAGEMENT</a></b>(2const), <b><a href="/docs/linux/man/2-pr_mpx_disable_management/">PR_MPX_DISABLE_MANAGEMENT</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_name/">PR_SET_NAME</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_name/">PR_GET_NAME</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_no_new_privs/">PR_SET_NO_NEW_PRIVS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_no_new_privs/">PR_GET_NO_NEW_PRIVS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_pac_reset_keys/">PR_PAC_RESET_KEYS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_pdeathsig/">PR_SET_PDEATHSIG</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_pdeathsig/">PR_GET_PDEATHSIG</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_ptracer/">PR_SET_PTRACER</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_seccomp/">PR_SET_SECCOMP</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_seccomp/">PR_GET_SECCOMP</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_securebits/">PR_SET_SECUREBITS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_securebits/">PR_GET_SECUREBITS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_speculation_ctrl/">PR_SET_SPECULATION_CTRL</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_speculation_ctrl/">PR_GET_SPECULATION_CTRL</a></b>(2const), <b><a href="/docs/linux/man/2-pr_sve_set_vl/">PR_SVE_SET_VL</a></b>(2const), <b><a href="/docs/linux/man/2-pr_sve_get_vl/">PR_SVE_GET_VL</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_syscall_user_dispatch/">PR_SET_SYSCALL_USER_DISPATCH</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_tagged_addr_ctrl/">PR_SET_TAGGED_ADDR_CTRL</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_tagged_addr_ctrl/">PR_GET_TAGGED_ADDR_CTRL</a></b>(2const), <b><a href="/docs/linux/man/2-pr_task_perf_events_disable/">PR_TASK_PERF_EVENTS_DISABLE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_task_perf_events_enable/">PR_TASK_PERF_EVENTS_ENABLE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_thp_disable/">PR_SET_THP_DISABLE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_thp_disable/">PR_GET_THP_DISABLE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_tid_address/">PR_GET_TID_ADDRESS</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_timerslack/">PR_SET_TIMERSLACK</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_timerslack/">PR_GET_TIMERSLACK</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_timing/">PR_SET_TIMING</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_timing/">PR_GET_TIMING</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_tsc/">PR_SET_TSC</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_tsc/">PR_GET_TSC</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_unalign/">PR_SET_UNALIGN</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_unalign/">PR_GET_UNALIGN</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_auxv/">PR_GET_AUXV</a></b>(2const), <b><a href="/docs/linux/man/2-pr_set_mdwe/">PR_SET_MDWE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_get_mdwe/">PR_GET_MDWE</a></b>(2const), <b><a href="/docs/linux/man/2-pr_riscv_set_icache_flush_ctx/">PR_RISCV_SET_ICACHE_FLUSH_CTX</a></b>(2const), <b><a href="/docs/linux/man/2-pr_futex_hash/">PR_FUTEX_HASH</a></b>(2const), <b><a href="/docs/linux/man/5-core/">core</a></b>(5)</p>

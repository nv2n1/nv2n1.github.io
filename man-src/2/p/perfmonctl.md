---

title: "perfmonctl(2)"
name: "perfmonctl"
section: "2"
letter: "p"
url: "/docs/linux/man/2-perfmonctl/"
description: "perfmonctl – interface to IA-64 performance monitoring unit"
---

<p>perfmonctl – interface to IA-64 performance monitoring unit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;syscall.h&gt;
#include &lt;perfmon.h&gt;
long perfmonctl(int narg;
                int fd, int cmd, void arg[narg], int narg);</code></pre><p>Note: There is no glibc wrapper for this system call; see HISTORY.</p><h2>DESCRIPTION</h2>
<p>The IA-64-specific <b>perfmonctl</b>() system call provides an interface to the PMU (performance monitoring unit). The PMU consists of PMD (performance monitoring data) registers and PMC (performance monitoring control) registers, which gather hardware statistics.</p>
<p><b>perfmonctl</b>() applies the operation <i>cmd</i> to the input arguments specified by <i>arg</i>. The number of arguments is defined by <i>narg</i>. The <i>fd</i> argument specifies the perfmon context to operate on.</p>
<p>Supported values for <i>cmd</i> are:</p>
<dl> 
<dt><b>PFM_CREATE_CONTEXT</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_CREATE_CONTEXT, pfarg_context_t *</b><i>ctxt</i><b>, 1);</b></pre> Set up a context.</dd>
<dd>The <i>fd</i> parameter is ignored. A new perfmon context is created as specified in <i>ctxt</i> and its file descriptor is returned in <i>ctxt-&gt;ctx_fd</i>.</dd> 
 
<dd>The file descriptor can be used in subsequent calls to <b>perfmonctl</b>() and can be used to read event notifications (type <i>pfm_msg_t</i>) using <b><a href="/docs/linux/man/2-read/">read</a></b>(2). The file descriptor is pollable using <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</dd> 
 
<dd>The context can be destroyed by calling <b><a href="/docs/linux/man/2-close/">close</a></b>(2) on the file descriptor.</dd></dl>
<dl> 
<dt><b>PFM_WRITE_PMCS</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_WRITE_PMCS, pfarg_reg_t *</b><i>pmcs</i><b>, n);</b></pre> Set PMC registers.</dd> 
<dt><b>PFM_WRITE_PMDS</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_WRITE_PMDS, pfarg_reg_t *</b><i>pmds</i><b>, n);</b></pre> Set PMD registers.</dd> 
<dt><b>PFM_READ_PMDS</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_READ_PMDS, pfarg_reg_t *</b><i>pmds</i><b>, n);</b></pre> Read PMD registers.</dd> 
<dt><b>PFM_START</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_START, NULL, 0);</b></pre> Start monitoring.</dd> 
<dt><b>PFM_STOP</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_STOP, NULL, 0);</b></pre> Stop monitoring.</dd> 
<dt><b>PFM_LOAD_CONTEXT</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_LOAD_CONTEXT, pfarg_load_t *</b><i>largs</i><b>, 1);</b></pre> Attach the context to a thread.</dd> 
<dt><b>PFM_UNLOAD_CONTEXT</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_UNLOAD_CONTEXT, NULL, 0);</b></pre> Detach the context from a thread.</dd> 
<dt><b>PFM_RESTART</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_RESTART, NULL, 0);</b></pre> Restart monitoring after receiving an overflow notification.</dd> 
<dt><b>PFM_GET_FEATURES</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_GET_FEATURES, pfarg_features_t *</b><i>arg</i><b>, 1);</b></pre> </dd> 
<dt><b>PFM_DEBUG</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_DEBUG, </b><i>val</i><b>, 0);</b></pre> If <i>val</i> is nonzero, enable debugging mode, otherwise disable.</dd> 
<dt><b>PFM_GET_PMC_RESET_VAL</b></dt> 
<dd> <pre><b>perfmonctl(int </b><i>fd</i><b>, PFM_GET_PMC_RESET_VAL, pfarg_reg_t *</b><i>req</i><b>, n);</b></pre> Reset PMC registers to default values.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>perfmonctl</b>() returns zero when the operation is successful. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux on IA-64.</p> <h2>HISTORY</h2>
<p>Linux 2.4. Removed in Linux 5.10.</p>
<p>This system call was broken for many years, and was ultimately removed in Linux 5.10.</p>
<p>glibc does not provide a wrapper for this system call; on kernels where it exists, call it using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprof/">gprof</a></b>(1)</p>
<p>The perfmon2 interface specification</p>

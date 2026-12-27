---
title: "seccomp_attr_get(3)"
name: "seccomp_attr_get"
section: "3"
letter: "s"
url: "/docs/linux/man/3-seccomp_attr_get/"
description: "seccomp_attr_set, seccomp_attr_get – Manage the seccomp filter attributes"
---

<p>seccomp_attr_set, seccomp_attr_get – Manage the seccomp filter attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;seccomp.h&gt;
typedef void * scmp_filter_ctx;
enum scmp_filter_attr;
int seccomp_attr_set(scmp_filter_ctx ctx,
                     enum scmp_filter_attr attr, uint32_t value);
int seccomp_attr_get(scmp_filter_ctx ctx,
                     enum scmp_filter_attr attr, uint32_t *value);
Link with -lseccomp.</code></pre><h2>DESCRIPTION</h2>
<p>The <b>seccomp_attr_set</b>() function sets the different seccomp filter attributes while the <b>seccomp_attr_get</b>() function fetches the filter attributes. The seccomp filter attributes are tunable values that affect how the library behaves when generating and loading the seccomp filter into the kernel. The attributes are reset to their default values whenever the filter is initialized or reset via <b>seccomp_init</b>(3) or <b>seccomp_reset</b>(3).</p>
<p>The filter context <i>ctx</i> is the value returned by the call to <b>seccomp_init</b>(3).</p>
<p>Valid <i>attr</i> values are as follows:</p>
<dl> 
<dt><b>SCMP_FLTATR_ACT_DEFAULT</b></dt> 
<dd>The default filter action as specified in the call to <b>seccomp_init</b>(3) or <b>seccomp_reset</b>(3). This attribute is read-only.</dd> 
<dt><b>SCMP_FLTATR_ACT_BADARCH</b></dt> 
<dd>The filter action taken when the loaded filter does not match the architecture of the executing application. Defaults to the <b>SCMP_ACT_KILL</b> action.</dd> 
<dt><b>SCMP_FLTATR_CTL_NNP</b></dt> 
<dd>A flag to specify if the NO_NEW_PRIVS functionality should be enabled before loading the seccomp filter into the kernel. Setting this to off (<i>value</i> == 0) results in no action, meaning that loading the seccomp filter into the kernel will fail if CAP_SYS_ADMIN is missing and NO_NEW_PRIVS has not been externally set. Defaults to on (<i>value</i> == 1).</dd> 
<dt><b>SCMP_FLTATR_CTL_TSYNC</b></dt> 
<dd>A flag to specify if the kernel should attempt to synchronize the filters across all threads on <b>seccomp_load</b>(3). If the kernel is unable to synchronize all of the thread then the load operation will fail. This flag is only available on Linux Kernel 3.17 or greater; attempting to enable this flag on earlier kernels will result in an error being returned. Defaults to off (<i>value</i> == 0).</dd> 
<dt><b>SCMP_FLTATR_API_TSKIP</b></dt> 
<dd>A flag to specify if libseccomp should allow filter rules to be created for the -1 syscall. The -1 syscall value can be used by tracer programs to skip specific syscall invocations, see <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) for more information. Defaults to off (<i>value</i> == 0).</dd> 
<dt><b>SCMP_FLTATR_CTL_LOG</b></dt> 
<dd>A flag to specify if the kernel should log all filter actions taken except for the <b>SCMP_ACT_ALLOW</b> action. Defaults to off (<i>value</i> == 0).</dd> 
<dt><b>SCMP_FLTATR_CTL_SSB</b></dt> 
<dd>A flag to disable Speculative Store Bypass mitigations for this filter. Defaults to off (<i>value</i> == 0).</dd> 
<dt><b>SCMP_FLTATR_CTL_OPTIMIZE</b></dt> 
<dd>A flag to specify the optimization level of the seccomp filter. By default libseccomp generates a set of sequential ´if´ statements for each rule in the filter. <b>seccomp_syscall_priority</b>(3) can be used to prioritize the order for the default cause. The binary tree optimization sorts by syscall numbers and generates consistent <b>O(log n)</b> filter traversal for every rule in the filter. The binary tree may be advantageous for large filters. Note that <b>seccomp_syscall_priority</b>(3) is ignored when SCMP_FLTATR_CTL_OPTIMIZE == 2.</dd>
</dl> <p>The different optimization levels are described below:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Reserved value, not currently used.</dd> 
<dt><b>1</b></dt> 
<dd>Rules sorted by priority and complexity (DEFAULT).</dd> 
<dt><b>2</b></dt> 
<dd>Binary tree sorted by syscall number.</dd>
</dl> <dl> 
<dt><b>SCMP_FLTATR_API_SYSRAWRC</b></dt> 
<dd>A flag to specify if libseccomp should pass system error codes back to the caller instead of the default -ECANCELED. Defaults to off (<i>value</i> == 0).</dd> 
<dt><b>SCMP_FLTATR_CTL_WAITKILL</b></dt> 
<dd>A flag to specify if libseccomp should request wait killable semantics when possible. Defaults to off (<i>value</i> == 0).</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns zero on success or one of the following error codes on failure:</p>
<dl> 
<dt><b>-EACCES</b></dt> 
<dd>Setting the attribute with the given value is not allowed.</dd> 
<dt><b>-EEXIST</b></dt> 
<dd>The attribute does not exist.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>Invalid input, either the context or architecture token is invalid.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>The library doesn't support the particular operation.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;seccomp.h&gt;
int main(int argc, char *argv[])
{
	int rc = -1;
	scmp_filter_ctx ctx;
	ctx = seccomp_init(SCMP_ACT_ALLOW);
	if (ctx == NULL)
		goto out;
	/* ... */
	rc = seccomp_attr_set(ctx, SCMP_FLTATR_ACT_BADARCH, SCMP_ACT_TRAP);
	if (rc &lt; 0)
		goto out;
	/* ... */
out:
	seccomp_release(ctx);
	return -rc;
}</pre> <h2>NOTES</h2>
<p>While the seccomp filter can be generated independent of the kernel, kernel support is required to load and enforce the seccomp filter generated by libseccomp.</p>
<p>The libseccomp project site, with more information and the source code repository, can be found at https://github.com/seccomp/libseccomp. This tool, as well as the libseccomp library, is currently under development, please report any bugs at the project site or directly to the author.</p> <h2>AUTHOR</h2>
<p>Paul Moore &lt;paul@paul-moore.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>seccomp_init</b>(3), <b>seccomp_reset</b>(3), <b>seccomp_load</b>(3), <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2)</p>

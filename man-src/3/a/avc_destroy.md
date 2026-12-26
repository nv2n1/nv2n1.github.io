---

title: "avc_destroy(3)"
name: "avc_destroy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_destroy/"
description: "avc_open, avc_destroy, avc_reset, avc_cleanup – userspace SELinux AVC setup and teardown"
---

<p>avc_open, avc_destroy, avc_reset, avc_cleanup – userspace SELinux AVC setup and teardown</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
int avc_open(const struct selinux_opt *options, unsigned nopt);
void avc_destroy(void);
int avc_reset(void);
void avc_cleanup(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>avc_open</b>() initializes the userspace AVC and must be called before any other AVC operation can be performed.</p>
<p><b>avc_destroy</b>() destroys the userspace AVC, freeing all internal memory structures. After this call has been made, <b>avc_open</b>() must be called again before any AVC operations can be performed. <b>avc_destroy</b>() also closes the SELinux status page, which might have been opened manually by <b><a href="/docs/linux/man/3-selinux_status_open/">selinux_status_open</a></b>(3).</p>
<p><b>avc_reset</b>() flushes the userspace AVC, causing it to forget any cached access decisions. The userspace AVC normally calls this function automatically when needed, see <b>NETLINK NOTIFICATION</b> below.</p>
<p><b>avc_cleanup</b>() attempts to free unused memory within the userspace AVC, but does not flush any cached access decisions. Under normal operation, calling this function should not be necessary.</p> <h2>OPTIONS</h2>
<p>The userspace AVC obeys callbacks set via <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), in particular the logging and audit callbacks.</p>
<p>The options which may be passed to <b>avc_open</b>() include the following:</p>
<dl> 
<dt><b>AVC_OPT_SETENFORCE</b></dt> 
<dd>This option forces the userspace AVC into enforcing mode if the option value is non-NULL; permissive mode otherwise. The system enforcing mode will be ignored.</dd>
</dl> <h2>KERNEL STATUS PAGE</h2>
<p>Linux kernel version 2.6.37 supports the SELinux kernel status page, enabling userspace applications to <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) SELinux status state in read-only mode to avoid system calls during the cache hit code path.</p>
<p><b>avc_open</b>() calls <b><a href="/docs/linux/man/3-selinux_status_open/">selinux_status_open</a></b>(3) to initialize the selinux status state.</p>
<p><b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3) and <b><a href="/docs/linux/man/3-selinux_check_access/">selinux_check_access</a></b>(3) both check for status updates through calls to <b><a href="/docs/linux/man/3-selinux_status_updated/">selinux_status_updated</a></b>(3) at the start of each permission query and take the appropriate action.</p>
<p>Two status types are currently implemented. <b>setenforce</b> events will change the effective enforcing state used within the AVC, and <b>policyload</b> events will result in a cache flush.</p> <h2>NETLINK NOTIFICATION</h2>
<p>In the event that the kernel status page is not successfully <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)'ed the AVC will default to the netlink fallback mechanism, which opens a netlink socket for receiving status updates. <b>setenforce</b> and <b>policyload</b> events will have the same results as for the status page implementation, but all status update checks will now require a system call.</p> <h2>RETURN VALUE</h2>
<p>Functions with a return value return zero on success. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_check_access/">selinux_check_access</a></b>(3), <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3), <b><a href="/docs/linux/man/3-avc_context_to_sid/">avc_context_to_sid</a></b>(3), <b><a href="/docs/linux/man/3-avc_cache_stats/">avc_cache_stats</a></b>(3), <b><a href="/docs/linux/man/3-avc_add_callback/">avc_add_callback</a></b>(3), <b><a href="/docs/linux/man/3-selinux_status_open/">selinux_status_open</a></b>(3), <b><a href="/docs/linux/man/3-selinux_status_updated/">selinux_status_updated</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/3-security_compute_av/">security_compute_av</a></b>(3)</p>

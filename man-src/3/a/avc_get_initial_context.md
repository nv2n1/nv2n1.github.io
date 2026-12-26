---

title: "avc_get_initial_context(3)"
name: "avc_get_initial_context"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_get_initial_context/"
description: "avc_context_to_sid, avc_sid_to_context, avc_get_initial_sid – obtain and manipulate SELinux security ID's"
---

<p>avc_context_to_sid, avc_sid_to_context, avc_get_initial_sid – obtain and manipulate SELinux security ID's</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
int avc_context_to_sid(const char *ctx, security_id_t *sid);
int avc_sid_to_context(security_id_t sid, char **ctx);
int avc_get_initial_sid(const char *name, security_id_t *sid);</code></pre><h2>DESCRIPTION</h2>
<p>Security ID's (SID's) are opaque representations of security contexts, managed by the userspace AVC.</p>
<p><b>avc_context_to_sid</b>() returns a SID for the given <i>context</i> in the memory referenced by <i>sid</i>.</p>
<p><b>avc_sid_to_context</b>() returns a copy of the context represented by <i>sid</i> in the memory referenced by <i>ctx</i>. The user must free the copy with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3).</p>
<p><b>avc_get_initial_sid</b>() returns a SID for the kernel initial security identifier specified by <i>name</i>.</p> <h2>RETURN VALUE</h2>
<p><b>avc_context_to_sid</b>() and <b>avc_sid_to_context</b>() return zero on success. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>NOTES</h2>
<p>As of libselinux version 2.0.86, SID's are no longer reference counted. A SID will be valid from the time it is first obtained until the next call to <b><a href="/docs/linux/man/3-avc_destroy/">avc_destroy</a></b>(3). The <b><a href="/docs/linux/man/3-sidget/">sidget</a></b>(3) and <b><a href="/docs/linux/man/3-sidput/">sidput</a></b>(3) functions, formerly used to adjust the reference count, are no-ops and are deprecated.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3), <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3), <b><a href="/docs/linux/man/3-avc_cache_stats/">avc_cache_stats</a></b>(3), <b><a href="/docs/linux/man/3-avc_add_callback/">avc_add_callback</a></b>(3), <b><a href="/docs/linux/man/3-getcon/">getcon</a></b>(3), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>

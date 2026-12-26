---

title: "avc_has_perm_noaudit(3)"
name: "avc_has_perm_noaudit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_has_perm_noaudit/"
description: "avc_has_perm, avc_has_perm_noaudit, avc_audit, avc_entry_ref_init – obtain and audit SELinux access decisions"
---

<p>avc_has_perm, avc_has_perm_noaudit, avc_audit, avc_entry_ref_init – obtain and audit SELinux access decisions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
void avc_entry_ref_init(struct avc_entry_ref *aeref);
int avc_has_perm(security_id_t ssid, security_id_t tsid,
security_class_t tclass, access_vector_t requested,
struct avc_entry_ref *aeref, void *auditdata);
int avc_has_perm_noaudit(security_id_t ssid, security_id_t tsid,
security_class_t tclass, access_vector_t requested,
struct avc_entry_ref *aeref, struct av_decision *avd);
void avc_audit(security_id_t ssid, security_id_t tsid,
security_class_t tclass, access_vector_t requested,
struct av_decision *avd, int result, void *auditdata);</code></pre><h2>DESCRIPTION</h2>
<p>Direct use of these functions is generally discouraged in favor of the higher level interface <b><a href="/docs/linux/man/3-selinux_check_access/">selinux_check_access</a>(3)</b> since the latter automatically handles the dynamic mapping of class and permission names to their policy values and proper handling of allow_unknown.</p>
<p>When using any of the functions that take policy integer values for classes or permissions as inputs, use <b><a href="/docs/linux/man/3-string_to_security_class/">string_to_security_class</a>(3)</b> and <b><a href="/docs/linux/man/3-string_to_av_perm/">string_to_av_perm</a>(3)</b> to map the class and permission names to their policy values. These values may change across a policy reload, so they should be re-acquired on every use or using a <b>SELINUX_CB_POLICYLOAD</b> callback set via <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a>(3).</b></p>
<p>An alternative approach is to use <b><a href="/docs/linux/man/3-selinux_set_mapping/">selinux_set_mapping</a>(3)</b> to create a mapping from class and permission index values used by the application to the policy values, thereby allowing the application to pass its own fixed constants for the classes and permissions to these functions and internally mapping them on demand. However, this also requires setting up a callback as above to address policy reloads.</p>
<p><b>avc_entry_ref_init</b>() initializes an <b>avc_entry_ref</b> structure; see <b>ENTRY REFERENCES</b> below. This function may be implemented as a macro.</p>
<p><b>avc_has_perm</b>() checks whether the <i>requested</i> permissions are granted for subject SID <i>ssid</i> and target SID <i>tsid</i>, interpreting the permissions based on <i>tclass</i> and updating <i>aeref</i>, if non-NULL, to refer to a cache entry with the resulting decision. The granting or denial of permissions is audited in accordance with the policy. The <i>auditdata</i> parameter is for supplemental auditing; see <b>avc_audit</b>() below.</p>
<p><b>avc_has_perm_noaudit</b>() behaves as <b>avc_has_perm</b>() without producing an audit message. The access decision is returned in <i>avd</i> and can be passed to <b>avc_audit</b>() explicitly.</p>
<p><b>avc_audit</b>() produces an audit message for the access query represented by <i>ssid</i>, <i>tsid</i>, <i>tclass</i>, and <i>requested</i>, with a decision represented by <i>avd</i>. Pass the value returned by <b>avc_has_perm_noaudit</b>() as <i>result</i>. The <i>auditdata</i> parameter is passed to the user-supplied <b>func_audit</b> callback and can be used to add supplemental information to the audit message; see <b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3).</p> <h2>ENTRY REFERENCES</h2>
<p>Entry references can be used to speed cache performance for repeated queries on the same subject and target. The userspace AVC will check the <i>aeref</i> argument, if supplied, before searching the cache on a permission query. After a query is performed, <i>aeref</i> will be updated to reference the cache entry for that query. A subsequent query on the same subject and target will then have the decision at hand without having to walk the cache.</p>
<p>After declaring an <b>avc_entry_ref</b> structure, use <b>avc_entry_ref_init</b>() to initialize it before passing it to <b>avc_has_perm</b>() or <b>avc_has_perm_noaudit</b>() for the first time. Using an uninitialized structure will produce undefined behavior.</p> <h2>RETURN VALUE</h2>
<p>If requested permissions are granted, zero is returned. If requested permissions are denied or an error occurred, -1 is returned and <i>errno</i> is set appropriately.</p>
<p>In permissive mode, zero will be returned and <i>errno</i> unchanged even if permissions were denied. <b>avc_has_perm</b>() will still produce an audit message in this case.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EACCES</b></dt> 
<dd>A requested permission was denied.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>tclass</i> and/or the security contexts referenced by <i>ssid</i> and <i>tsid</i> are not recognized by the currently loaded policy.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>NOTES</h2>
<p>Internal errors encountered by the userspace AVC may cause certain values of <i>errno</i> to be returned unexpectedly. For example, netlink socket errors may produce <b>EACCES</b> or <b>EINVAL</b>. Make sure that userspace object managers are granted appropriate access to netlink by the policy.</p> <h2>AUTHOR</h2>
<p>Originally Eamon Walsh. Updated by Stephen Smalley &lt;stephen.smalley.work@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_check_access/">selinux_check_access</a>(3),</b> <b><a href="/docs/linux/man/3-string_to_security_class/">string_to_security_class</a>(3),</b> <b><a href="/docs/linux/man/3-string_to_av_perm/">string_to_av_perm</a>(3),</b> <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a>(3),</b> <b><a href="/docs/linux/man/3-selinux_set_mapping/">selinux_set_mapping</a>(3),</b> <b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3), <b><a href="/docs/linux/man/3-avc_context_to_sid/">avc_context_to_sid</a></b>(3), <b><a href="/docs/linux/man/3-avc_cache_stats/">avc_cache_stats</a></b>(3), <b><a href="/docs/linux/man/3-avc_add_callback/">avc_add_callback</a></b>(3), <b><a href="/docs/linux/man/3-security_compute_av/">security_compute_av</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>

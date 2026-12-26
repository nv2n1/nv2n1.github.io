---

title: "avc_add_callback(3)"
name: "avc_add_callback"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_add_callback/"
description: "avc_add_callback – additional event notification for SELinux userspace object managers"
---

<p>avc_add_callback – additional event notification for SELinux userspace object managers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
int avc_add_callback(int (*callback)(uint32_t event,
security_id_t ssid,
security_id_t tsid,
security_class_t tclass,
access_vector_t perms,
access_vector_t *out_retained),
uint32_t events, security_id_t ssid,
security_id_t tsid, security_class_t tclass,
access_vector_t perms);</code></pre><h2>DESCRIPTION</h2>
<p><b>avc_add_callback</b>() is used to register callback functions on security events. The purpose of this functionality is to allow userspace object managers to take additional action when a policy change, usually a policy reload, causes permissions to be granted or revoked.</p>
<p><i>events</i> is the bitwise-<i>or</i> of security events on which to register the callback; see <b>SECURITY EVENTS</b> below.</p>
<p><i>ssid</i>, <i>tsid</i>, <i>tclass</i>, and <i>perms</i> specify the source and target SID's, target class, and specific permissions that the callback wishes to monitor. The special symbol <b>SECSID_WILD</b> may be passed as the <i>source</i> or <i>target</i> and will cause any SID to match.</p>
<p><i>callback</i> is the callback function provided by the userspace object manager. The <i>event</i> argument indicates the security event which occurred; the remaining arguments are interpreted according to the event as described below. The return value of the callback should be zero on success, -1 on error with <i>errno</i> set appropriately (but see <b>RETURN VALUE</b> below).</p> <h2>SECURITY EVENTS</h2>
<p>In all cases below, <i>ssid</i> and/or <i>tsid</i> may be set to <b>SECSID_WILD</b>, indicating that the change applies to all source and/or target SID's. Unless otherwise indicated, the <i>out_retained</i> parameter is unused.</p>
<dl> 
<dt><b>AVC_CALLBACK_GRANT</b></dt> 
<dd>Previously denied permissions are now granted for <i>ssid</i>, <i>tsid</i> with respect to <i>tclass</i>. <i>perms</i> indicates the permissions to grant.</dd> 
<dt><b>AVC_CALLBACK_TRY_REVOKE</b></dt> 
<dd>Previously granted permissions are now conditionally revoked for <i>ssid</i>, <i>tsid</i> with respect to <i>tclass</i>. <i>perms</i> indicates the permissions to revoke. The callback should set <i>out_retained</i> to the subset of <i>perms</i> which are retained as migrated permissions. Note that <i>out_retained</i> is ignored if the callback returns -1.</dd> 
<dt><b>AVC_CALLBACK_REVOKE</b></dt> 
<dd>Previously granted permissions are now unconditionally revoked for <i>ssid</i>, <i>tsid</i> with respect to <i>tclass</i>. <i>perms</i> indicates the permissions to revoke.</dd> 
<dt><b>AVC_CALLBACK_RESET</b></dt> 
<dd>Indicates that the cache was flushed. The SID, class, and permission arguments are unused and are set to NULL.</dd> 
<dt><b>AVC_CALLBACK_AUDITALLOW_ENABLE</b></dt> 
<dd>The permissions given by <i>perms</i> should now be audited when granted for <i>ssid</i>, <i>tsid</i> with respect to <i>tclass</i>.</dd> 
<dt><b>AVC_CALLBACK_AUDITALLOW_DISABLE</b></dt> 
<dd>The permissions given by <i>perms</i> should no longer be audited when granted for <i>ssid</i>, <i>tsid</i> with respect to <i>tclass</i>.</dd> 
<dt><b>AVC_CALLBACK_AUDITDENY_ENABLE</b></dt> 
<dd>The permissions given by <i>perms</i> should now be audited when denied for <i>ssid</i>, <i>tsid</i> with respect to <i>tclass</i>.</dd> 
<dt><b>AVC_CALLBACK_AUDITDENY_DISABLE</b></dt> 
<dd>The permissions given by <i>perms</i> should no longer be audited when denied for <i>ssid</i>, <i>tsid</i> with respect to <i>tclass</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>avc_add_callback</b>() returns zero. On error, -1 is returned and <i>errno</i> is set appropriately.</p>
<p>A return value of -1 from a callback is interpreted as a failed policy operation. If such a return value is encountered, all remaining callbacks registered on the event are called. In threaded mode, the netlink handler thread may then terminate and cause the userspace AVC to return <b>EINVAL</b> on all further permission checks until <b><a href="/docs/linux/man/3-avc_destroy/">avc_destroy</a></b>(3) is called. In non-threaded mode, the permission check on which the error occurred will return -1 and the value of <i>errno</i> encountered to the caller. In both cases, a log message is produced and the kernel may be notified of the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>NOTES</h2>
<p>If the userspace AVC is running in threaded mode, callbacks registered via <b>avc_add_callback</b>() may be executed in the context of the netlink handler thread. This will likely introduce synchronization issues requiring the use of locks. See <b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3).</p>
<p>Support for dynamic revocation and retained permissions is mostly unimplemented in the SELinux kernel module. The only security event that currently gets exercised is <b>AVC_CALLBACK_RESET</b>.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3), <b><a href="/docs/linux/man/3-avc_has_perm/">avc_has_perm</a></b>(3), <b><a href="/docs/linux/man/3-avc_context_to_sid/">avc_context_to_sid</a></b>(3), <b><a href="/docs/linux/man/3-avc_cache_stats/">avc_cache_stats</a></b>(3), <b><a href="/docs/linux/man/3-security_compute_av/">security_compute_av</a></b>(3) <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>

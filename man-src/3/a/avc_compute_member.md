---

title: "avc_compute_member(3)"
name: "avc_compute_member"
section: "3"
letter: "a"
url: "/docs/linux/man/3-avc_compute_member/"
description: "avc_compute_create, avc_compute_member – obtain SELinux label for new object"
---

<p>avc_compute_create, avc_compute_member – obtain SELinux label for new object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
#include &lt;selinux/avc.h&gt;
int avc_compute_create(security_id_t ssid, security_id_t tsid,
security_class_t tclass, security_id_t *newsid);
int avc_compute_member(security_id_t ssid, security_id_t tsid,
security_class_t tclass, security_id_t *newsid);</code></pre><h2>DESCRIPTION</h2>
<p><b>avc_compute_create</b>() is used to compute a SID to use for labeling a new object in a particular class based on a SID pair. This call is identical to <b>security_compute_create</b>(), but does not require converting from userspace SID's to contexts and back again.</p>
<p><b>avc_compute_member</b>() is used to compute a SID to use for labeling a polyinstantiated object instance of a particular class based on a SID pair. This call is identical to <b>security_compute_member</b>(), but does not require converting from userspace SID's to contexts and back again.</p>
<p>These functions return a SID for the computed context in the memory referenced by <i>sid</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>tclass</i> and/or the security contexts referenced by <i>ssid</i> and <i>tsid</i> are not recognized by the currently loaded policy.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-avc_init/">avc_init</a></b>(3), <b><a href="/docs/linux/man/3-avc_context_to_sid/">avc_context_to_sid</a></b>(3), <b><a href="/docs/linux/man/3-security_compute_create/">security_compute_create</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>

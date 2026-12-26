---
title: "security_get_initial_context_raw(3)"
name: "security_get_initial_context_raw"
section: "3"
letter: "s"
url: "/docs/linux/man/3-security_get_initial_context_raw/"
description: "security_compute_av, security_compute_av_flags, security_compute_create, security_compute_create_name, security_compute_relabel, security_compute_member, security_compute_user, security_validatetrans, security_get_initial_context – query the SELinux policy database in the kernel"
---

<p>security_compute_av, security_compute_av_flags, security_compute_create, security_compute_create_name, security_compute_relabel, security_compute_member, security_compute_user, security_validatetrans, security_get_initial_context - query the SELinux policy database in the kernel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int security_compute_av(const char *scon, const
    char *tcon, security_class_t tclass,
    access_vector_t requested, struct av_decision
    *avd);
int security_compute_av_raw(const char *scon,
    const char *tcon, security_class_t tclass,
    access_vector_t requested, struct av_decision
    *avd);
int security_compute_av_flags(const char *scon,
    const char *tcon, security_class_t tclass,
    access_vector_t requested, struct av_decision
    *avd);
int security_compute_av_flags_raw(const char
    *scon, const char *tcon, security_class_t
    tclass, access_vector_t requested, struct
    av_decision *avd);
int security_compute_create(const char *scon,
    const char *tcon, security_class_t tclass, char
    **newcon);
int security_compute_create_raw(const char *scon,
    const char *tcon, security_class_t tclass, char
    **newcon);
int security_compute_create_name(const char
    *scon, const char *tcon, security_class_t
    tclass, const char *objname, char
    **newcon);
int security_compute_create_name_raw(const char
    *scon, const char *tcon, security_class_t
    tclass, const char *objname, char
    **newcon);
int security_compute_relabel(const char *scon,
    const char *tcon, security_class_t tclass, char
    **newcon);
int security_compute_relabel_raw(const char
    *scon, const char *tcon, security_class_t
    tclass, char **newcon);
int security_compute_member(const char *scon,
    const char *tcon, security_class_t tclass, char
    **newcon);
int security_compute_member_raw(const char *scon,
    const char *tcon, security_class_t tclass, char
    **newcon);
int security_compute_user(const char *scon, const
    char *username, char ***con);
int security_compute_user_raw(const char *scon,
    const char *username, char ***con);
int security_validatetrans(const char *scon,
    const char *tcon, security_class_t tclass, const
    char *newcon);
int security_validatetrans_raw(const char *scon,
    const char *tcon, security_class_t tclass, const
    char *newcon);
int security_get_initial_context(const char
    *name, char **con);
int security_get_initial_context_raw(const char
    *name, char **con);
int selinux_check_access(const char *scon, const
    char *tcon, const char *class, const char
    *perm, void *auditdata);
int selinux_check_passwd_access(access_vector_t
    requested);
int checkPasswdAccess(access_vector_t
    requested);</code></pre><h2>DESCRIPTION</h2>
<p>This family of functions is used to obtain policy decisions from the SELinux kernel security server (policy engine). In general, direct use of <b>security_compute_av</b>() and its variant interfaces is discouraged in favor of using <b>selinux_check_access</b>() since the latter automatically handles the dynamic mapping of class and permission names to their policy values, initialization and use of the Access Vector Cache (AVC), and proper handling of per-domain and global permissive mode and allow_unknown.</p>
<p>When using any of the functions that take policy integer values for classes or permissions as inputs, use <b><a href="/docs/linux/man/3-string_to_security_class/">string_to_security_class</a>(3)</b> and <b><a href="/docs/linux/man/3-string_to_av_perm/">string_to_av_perm</a>(3)</b> to map the class and permission names to their policy values. These values may change across a policy reload, so they should be re-acquired on every use or using a <b>SELINUX_CB_POLICYLOAD</b> callback set via <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a>(3).</b></p>
<p>An alternative approach is to use <b><a href="/docs/linux/man/3-selinux_set_mapping/">selinux_set_mapping</a>(3)</b> to create a mapping from class and permission index values used by the application to the policy values, thereby allowing the application to pass its own fixed constants for the classes and permissions to these functions and internally mapping them on demand. However, this also requires setting up a callback as above to address policy reloads.</p>
<p><b>security_compute_av</b>() queries whether the policy permits the source context <i>scon</i> to access the target context <i>tcon</i> via class <i>tclass</i> with the <i>requested</i> access vector. The decision is returned in <i>avd</i>.</p>
<p><b>security_compute_av_flags</b>() is identical to <b>security_compute_av</b> but additionally sets the <i>flags</i> field of <i>avd</i>. Currently one flag is supported: <b>SELINUX_AVD_FLAGS_PERMISSIVE</b>, which indicates the decision is computed on a permissive domain.</p>
<p><b>security_compute_create</b>() is used to compute a context to use for labeling a new object in a particular class based on a SID pair.</p>
<p><b>security_compute_create_name</b>() is identical to <b>security_compute_create</b>() but also takes name of the new object in creation as an argument. When <b>TYPE_TRANSITION</b> rule on the given class and a SID pair has object name extension, we shall be able to obtain a correct <i>newcon</i> according to the security policy. Note that this interface is only supported on the linux 2.6.40 or later. In the older kernel, the object name will be simply ignored.</p>
<p><b>security_compute_relabel</b>() is used to compute the new context to use when relabeling an object, it is used in the pam_selinux.so source and the newrole source to determine the correct label for the tty at login time, but can be used for other things.</p>
<p><b>security_compute_member</b>() is used to compute the context to use when labeling a polyinstantiated object instance.</p>
<p><b>security_compute_user</b>() is used to determine the set of user contexts that can be reached from a source context. This function is deprecated; use <b><a href="/docs/linux/man/3-get_ordered_context_list/">get_ordered_context_list</a></b>(3) instead.</p>
<p><b>security_validatetrans</b>() is used to determine if a transition from scon to newcon using tcon as the object is valid for object class tclass. This checks against the mlsvalidatetrans and validatetrans constraints in the loaded policy. Returns 0 if allowed, and -1 if an error occurred with errno set.</p>
<p><b>security_get_initial_context</b>() is used to get the context of a kernel initial security identifier specified by <i>name</i></p>
<p><b>security_compute_av_raw</b>(), <b>security_compute_av_flags_raw</b>(), <b>security_compute_create_raw</b>(), <b>security_compute_create_name_raw</b>(), <b>security_compute_relabel_raw</b>(), <b>security_compute_member_raw</b>(), <b>security_compute_user_raw</b>() <b>security_validatetrans_raw</b>() and <b>security_get_initial_context_raw</b>() behave identically to their non-raw counterparts but do not perform context translation.</p>
<p><b>selinux_check_access</b>() is used to check if the source context has the access permission for the specified class on the target context.</p>
<p><b>selinux_check_passwd_access</b>() is used to check for a permission in the <i>passwd</i> class. <b>selinux_check_passwd_access</b>() uses <b><a href="/docs/linux/man/3-getprevcon/">getprevcon</a>(3)</b> for the source and target security contexts.</p>
<p><b>checkPasswdAccess</b>() is a deprecated alias of the <b>selinux_check_passwd_access</b>() function.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success or -1 on error.</p> <h2>CAVEATS</h2>
<p>These functions are not thread-safe, you have to protect them from concurrent calls using exclusive locks when multiple threads are executing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-string_to_security_class/">string_to_security_class</a></b>(3), <b><a href="/docs/linux/man/3-string_to_av_perm/">string_to_av_perm</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_mapping/">selinux_set_mapping</a></b>(3), <b><a href="/docs/linux/man/3-getprevcon/">getprevcon</a></b>(3), <b><a href="/docs/linux/man/3-get_ordered_context_list/">get_ordered_context_list</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>

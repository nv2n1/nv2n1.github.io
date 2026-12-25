---
title: "pam_setcred(3)"
name: "pam_setcred"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_setcred/"
description: "pam_setcred – establish / delete user credentials"
---

<p>pam_setcred – establish / delete user credentials</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_appl.h&gt;
int pam_setcred(pam_handle_t *pamh,
    int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_setcred</b> function is used to establish, maintain and delete the credentials of a user. It should be called to set the credentials after a user has been authenticated and before a session is opened for the user (with <b><a href="/docs/linux/man/3-pam_open_session/">pam_open_session</a></b>(3)). The credentials should be deleted after the session has been closed (with <b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3)).</p>
<p>A credential is something that the user possesses. It is some property, such as a <i>Kerberos</i> ticket, or a supplementary group membership that make up the uniqueness of a given user. On a Linux system the user's <i>UID</i> and <i>GID</i>'s are credentials too. However, it has been decided that these properties (along with the default supplementary groups of which the user is a member) are credentials that should be set directly by the application and not by PAM. Such credentials should be established, by the application, prior to a call to this function. For example, <b>initgroups</b>(2) (or equivalent) should have been performed.</p>
<p>Valid <i>flags</i>, any one of which, may be logically OR'd with <b>PAM_SILENT</b>, are:</p>
<p>PAM_ESTABLISH_CRED</p>
<p>Initialize the credentials for the user.</p>
<p>PAM_DELETE_CRED</p>
<p>Delete the user's credentials.</p>
<p>PAM_REINITIALIZE_CRED</p>
<p>Fully reinitialize the user's credentials.</p>
<p>PAM_REFRESH_CRED</p>
<p>Extend the lifetime of the existing credentials.</p> <h2>RETURN VALUES</h2>
<p>PAM_BUF_ERR</p>
<p>Memory buffer error.</p>
<p>PAM_CRED_ERR</p>
<p>Failed to set user credentials.</p>
<p>PAM_CRED_EXPIRED</p>
<p>User credentials are expired.</p>
<p>PAM_CRED_UNAVAIL</p>
<p>Failed to retrieve user credentials.</p>
<p>PAM_SUCCESS</p>
<p>Data was successful stored.</p>
<p>PAM_SYSTEM_ERR</p>
<p>A NULL pointer was submitted as PAM handle, the function was called by a module or another system error occurred.</p>
<p>PAM_USER_UNKNOWN</p>
<p>User is not known to an authentication module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3), <b><a href="/docs/linux/man/3-pam_open_session/">pam_open_session</a></b>(3), <b><a href="/docs/linux/man/3-pam_close_session/">pam_close_session</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3)</p>

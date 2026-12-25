---
title: "pam_sm_setcred(3)"
name: "pam_sm_setcred"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_sm_setcred/"
description: "pam_sm_setcred – PAM service function to alter credentials"
---

<p>pam_sm_setcred – PAM service function to alter credentials</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int pam_sm_setcred(pam_handle_t *pamh,
    int flags, int argc,
    const char **argv);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_sm_setcred</b> function is the service module's implementation of the <b><a href="/docs/linux/man/3-pam_setcred/">pam_setcred</a></b>(3) interface.</p>
<p>This function performs the task of altering the credentials of the user with respect to the corresponding authorization scheme. Generally, an authentication module may have access to more information about a user than their authentication token. This function is used to make such information available to the application. It should only be called <i>after</i> the user has been authenticated but before a session has been established.</p>
<p>Valid flags, which may be logically OR'd with <i>PAM_SILENT</i>, are:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p>
<p>PAM_ESTABLISH_CRED</p>
<p>Initialize the credentials for the user.</p>
<p>PAM_DELETE_CRED</p>
<p>Delete the credentials associated with the authentication service.</p>
<p>PAM_REINITIALIZE_CRED</p>
<p>Reinitialize the user credentials.</p>
<p>PAM_REFRESH_CRED</p>
<p>Extend the lifetime of the user credentials.</p>
<p>The way the <b>auth</b> stack is navigated in order to evaluate the <b>pam_setcred</b>() function call, independent of the <b>pam_sm_setcred</b>() return codes, is exactly the same way that it was navigated when evaluating the <b>pam_authenticate</b>() library call. Typically, if a stack entry was ignored in evaluating <b>pam_authenticate</b>(), it will be ignored when libpam evaluates the <b>pam_setcred</b>() function call. Otherwise, the return codes from each module specific <b>pam_sm_setcred</b>() call are treated as <b>required</b>.</p> <h2>RETURN VALUES</h2>
<p>PAM_CRED_UNAVAIL</p>
<p>This module cannot retrieve the user's credentials.</p>
<p>PAM_CRED_EXPIRED</p>
<p>The user's credentials have expired.</p>
<p>PAM_CRED_ERR</p>
<p>This module was unable to set the credentials of the user.</p>
<p>PAM_SUCCESS</p>
<p>The user credential was successfully set.</p>
<p>PAM_USER_UNKNOWN</p>
<p>The user is not known to this authentication module.</p>
<p>These, non-<i>PAM_SUCCESS</i>, return values will typically lead to the credential stack <i>failing</i>. The first such error will dominate in the return value of <b>pam_setcred</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam/">pam</a></b>(3), <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3), <b><a href="/docs/linux/man/3-pam_setcred/">pam_setcred</a></b>(3), <b><a href="/docs/linux/man/3-pam_sm_authenticate/">pam_sm_authenticate</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8)</p>

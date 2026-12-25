---
title: "pam_sm_authenticate(3)"
name: "pam_sm_authenticate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pam_sm_authenticate/"
description: "pam_sm_authenticate – PAM service function for user authentication"
---

<p>pam_sm_authenticate – PAM service function for user authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;security/pam_modules.h&gt;
int
    pam_sm_authenticate(pam_handle_t *pamh,
    int flags, int argc,
    const char **argv);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pam_sm_authenticate</b> function is the service module's implementation of the <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3) interface.</p>
<p>This function performs the task of authenticating the user.</p>
<p>Valid flags, which may be logically OR'd with <i>PAM_SILENT</i>, are:</p>
<p>PAM_SILENT</p>
<p>Do not emit any messages.</p>
<p>PAM_DISALLOW_NULL_AUTHTOK</p>
<p>Return <b>PAM_AUTH_ERR</b> if the database of authentication tokens for this authentication mechanism has a <i>NULL</i> entry for the user. Without this flag, such a <i>NULL</i> token will lead to a success without the user being prompted.</p> <h2>RETURN VALUES</h2>
<p>PAM_AUTH_ERR</p>
<p>Authentication failure.</p>
<p>PAM_CRED_INSUFFICIENT</p>
<p>For some reason the application does not have sufficient credentials to authenticate the user.</p>
<p>PAM_AUTHINFO_UNAVAIL</p>
<p>The modules were not able to access the authentication information. This might be due to a network or hardware failure etc.</p>
<p>PAM_SUCCESS</p>
<p>The authentication token was successfully updated.</p>
<p>PAM_USER_UNKNOWN</p>
<p>The supplied username is not known to the authentication service.</p>
<p>PAM_MAXTRIES</p>
<p>One or more of the authentication modules has reached its limit of tries authenticating the user. Do not try again.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pam/">pam</a></b>(3), <b><a href="/docs/linux/man/3-pam_authenticate/">pam_authenticate</a></b>(3), <b><a href="/docs/linux/man/3-pam_sm_setcred/">pam_sm_setcred</a></b>(3), <b><a href="/docs/linux/man/3-pam_strerror/">pam_strerror</a></b>(3), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8)</p>
